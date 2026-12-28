// The "air" between two emulated machines. One copy runs in each machine. It creates simulated Wi-Fi cards (mac80211_hwsim),
// takes every frame they send and carries it over a virtio-serial port to the other machine, where the other copy hands it to its cards.
// A frame counts as received ("ACK") only if a card in the other machine really took it: right address, right channel, switched on.
// Usage: airlink PORTNAME ADDRESS[@dBm]...      (one simulated card per address; dBm = how strongly the other side hears it)
//        airlink PORTNAME                       (only checks that the port exists: exit code 0 or 1)
#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <stddef.h>
#include <unistd.h>
#include <errno.h>
#include <fcntl.h>
#include <poll.h>
#include <time.h>
#include <sched.h>
#include <dirent.h>
#include <sys/socket.h>
#include <sys/un.h>
#include <linux/netlink.h>
#include <linux/genetlink.h>
#include <linux/rtnetlink.h>
typedef uint8_t u8; typedef uint16_t u16; typedef uint32_t u32; typedef uint64_t u64;
// Numbers from drivers/net/wireless/virtual/mac80211_hwsim.h (stable kernel interface)
enum { C_REGISTER=1, C_FRAME, C_TX_INFO, C_NEW_RADIO, C_ADD_MAC=7, C_DEL_MAC };
enum { A_RECEIVER=1, A_TRANSMITTER, A_FRAME, A_FLAGS, A_RX_RATE, A_SIGNAL, A_TX_INFO, A_COOKIE, A_CHANNELS, A_FREQ=19, A_PERM_ADDR=22, A_IFTYPES };
enum { F_REQ_STATUS=1, F_NO_ACK=2, F_ACKED=4 };
#define MAXFRAME 2400
#define MAGIC 0x52494157u
struct link { u32 magic; u16 len; u8 type, ok; u32 id, freq; int32_t signal; u32 sum; } __attribute__((packed));
enum { L_FRAME=1, L_ACK, L_HELLO };
struct radio { u8 perm[6], id[6], mac[16][6]; int nmac, signal; } R[4]; int nr;          // id: the name the kernel uses for the card
struct out { u32 id; u8 state, retries, acked, tx[6], info[8]; u32 flags; int32_t signal; u64 cookie, due; } O[1024]; // frames sent, waiting for their fate
enum { FREE, WAIT, REPORT };
struct seq { u8 kind; u32 seq, id; int32_t signal; } Q[4096]; enum { S_NONE, S_INJECT, S_STATUS };    // what a kernel answer belongs to
static int nl=-1, rt=-1, port=-1, family; static u32 seqno=1, nextid=1; static u64 next_due=~0ull, last_hello;
static char obuf[1<<18]; static size_t olen; static unsigned long n_out,n_in,n_lost,n_retry;

static u64 now(void){ struct timespec t; clock_gettime(CLOCK_MONOTONIC,&t); return t.tv_sec*1000ull+t.tv_nsec/1000000; }
static u32 sum(const void*p,size_t n){ const u8*b=p; u32 h=2166136261u; while(n--) h=(h^*b++)*16777619u; return h; }
static void die(const char*m){ perror(m); exit(1); }

// ---- netlink ----
struct msg { struct nlmsghdr n; struct genlmsghdr g; char b[4096]; };
static void begin(struct msg*m,int type,int cmd,int flags){ memset(m,0,sizeof(struct nlmsghdr)+sizeof(struct genlmsghdr)); m->n.nlmsg_len=NLMSG_LENGTH(GENL_HDRLEN); m->n.nlmsg_type=type; m->n.nlmsg_flags=NLM_F_REQUEST|flags; m->n.nlmsg_seq=seqno++; m->g.cmd=cmd; m->g.version=1; }
static void put(struct nlmsghdr*n,int type,const void*d,int len){ struct nlattr*a=(void*)((char*)n+NLMSG_ALIGN(n->nlmsg_len)); a->nla_type=type; a->nla_len=NLA_HDRLEN+len; memcpy((char*)a+NLA_HDRLEN,d,len); n->nlmsg_len=NLMSG_ALIGN(n->nlmsg_len)+NLA_ALIGN(a->nla_len); }
static void put32(struct nlmsghdr*n,int type,u32 v){ put(n,type,&v,4); }
static int nlopen(int proto){ int s=socket(AF_NETLINK,SOCK_RAW|SOCK_CLOEXEC,proto); struct sockaddr_nl a={.nl_family=AF_NETLINK}; if(s<0||bind(s,(void*)&a,sizeof a)) die("netlink"); return s; }
// Send and wait for the kernel's verdict (start-up only). Returns 0 or more = fine, negative = error. Keeps the attribute wanted.
static int ask(int s,struct nlmsghdr*n,int want,void*to,int tolen){
  char b[16384]; u32 seq=n->nlmsg_seq; if(send(s,n,n->nlmsg_len,0)<0) return -errno;
  for(;;){ int len=recv(s,b,sizeof b,0); if(len<0) return -errno;
    for(struct nlmsghdr*h=(void*)b;NLMSG_OK(h,(unsigned)len);h=NLMSG_NEXT(h,len)){ if(h->nlmsg_seq!=seq) continue;
      if(h->nlmsg_type==NLMSG_ERROR) return ((struct nlmsgerr*)NLMSG_DATA(h))->error;
      if(want){ struct nlattr*a=(void*)((char*)NLMSG_DATA(h)+GENL_HDRLEN); int l=h->nlmsg_len-NLMSG_LENGTH(GENL_HDRLEN);
        while(l>=NLA_HDRLEN&&a->nla_len>=NLA_HDRLEN&&a->nla_len<=l){ if((a->nla_type&NLA_TYPE_MASK)==want) memcpy(to,(char*)a+NLA_HDRLEN,tolen); l-=NLA_ALIGN(a->nla_len); a=(void*)((char*)a+NLA_ALIGN(a->nla_len)); } } } } }

// ---- the serial port to the other machine ----
static void open_port(const char*name){   // looked up by name under /sys, so it does not depend on udev having run
  for(int tries=0;tries<50;tries++,usleep(100000)){ DIR*d=opendir("/sys/class/virtio-ports"); struct dirent*e; if(!d) continue;
    while((e=readdir(d))){ char p[600],b[128]={0}; snprintf(p,sizeof p,"/sys/class/virtio-ports/%s/name",e->d_name); int f=open(p,O_RDONLY|O_CLOEXEC); if(f<0) continue;
      int n=read(f,b,sizeof b-1); close(f); if(n>0&&b[n-1]=='\n') b[n-1]=0; if(strcmp(b,name)) continue;
      snprintf(p,sizeof p,"/dev/%s",e->d_name); port=open(p,O_RDWR|O_NONBLOCK|O_CLOEXEC); break; }
    closedir(d); if(port>=0) return; }
  fprintf(stderr,"no serial port named %s: this machine has no simulated air\n",name); exit(1); }
static void flush_port(void){ size_t o=0; while(o<olen){ size_t c=olen-o>16384?16384:olen-o; ssize_t w=write(port,obuf+o,c); if(w<=0) break; o+=w; } if(o){ memmove(obuf,obuf+o,olen-o); olen-=o; } }
static void send_link(int type,int ok,u32 id,u32 freq,int signal,const void*d,int len){
  if(last_hello+3000<now()&&type!=L_HELLO){ n_lost++; return; }              // nobody on the other side: the frame is lost, as in real air
  if(olen+sizeof(struct link)+len>sizeof obuf){ n_lost++; return; }
  struct link h={MAGIC,len,type,ok,id,freq,signal,0}; h.sum=sum(&h,offsetof(struct link,sum))^sum(d,len);
  memcpy(obuf+olen,&h,sizeof h); memcpy(obuf+olen+sizeof h,d,len); olen+=sizeof h+len; }

// ---- frames ----
static int same(const u8*a,const u8*b){ return !memcmp(a,b,6); }
static struct radio* by_id(const u8*id){ for(int i=0;i<nr;i++) if(same(R[i].id,id)) return &R[i]; return 0; }
static void mac_add(struct radio*r,const u8*m){ for(int i=0;i<r->nmac;i++) if(same(r->mac[i],m)) return; if(r->nmac<16) memcpy(r->mac[r->nmac++],m,6); }
static void mac_del(struct radio*r,const u8*m){ for(int i=0;i<r->nmac;i++) if(same(r->mac[i],m)){ memmove(r->mac[i],r->mac[i+1],(--r->nmac-i)*6); return; } }
static int hexmac(const char*s,u8*m){ return sscanf(s,"%hhx:%hhx:%hhx:%hhx:%hhx:%hhx",m,m+1,m+2,m+3,m+4,m+5)==6; }
static int readmac(const char*dir,const char*rest,u8*m){ char p[600],b[32]={0}; snprintf(p,sizeof p,"/sys/class/net/%s/%s",dir,rest); int f=open(p,O_RDONLY|O_CLOEXEC); if(f<0) return 0; int n=read(f,b,31); close(f); return n>=17&&hexmac(b,m); }
static int card_find(struct radio*r){ // looks a card up by its address and reads the name the kernel uses for it (second line of "addresses")
  DIR*d=opendir("/sys/class/ieee80211"); struct dirent*e; int y=0; if(!d) return 0;
  while(!y&&(e=readdir(d))){ char p[600],b[128]={0}; u8 m[6]; if(e->d_name[0]=='.') continue; snprintf(p,sizeof p,"/sys/class/ieee80211/%s/addresses",e->d_name); int f=open(p,O_RDONLY|O_CLOEXEC); if(f<0) continue; read(f,b,sizeof b-1); close(f);
    if(hexmac(b,m)&&same(m,r->perm)){ y=1; char*l=strchr(b,'\n'); if(!l||!hexmac(l+1,r->id)) memcpy(r->id,m,6); } }
  closedir(d); return y; }
static struct radio* owner(const u8*m){   // which of our cards has this address? Kernel notices first, then the current interfaces (covers a restarted relay and changed addresses)
  for(int i=0;i<nr;i++) for(int j=0;j<R[i].nmac;j++) if(same(R[i].mac[j],m)) return &R[i];
  DIR*d=opendir("/sys/class/net"); struct dirent*e; struct radio*r=0; if(!d) return 0;
  while(!r&&(e=readdir(d))){ u8 a[6],p[6]; if(e->d_name[0]=='.'||!readmac(e->d_name,"phy80211/macaddress",p)||!readmac(e->d_name,"address",a)||!same(a,m)) continue; for(int i=0;i<nr;i++) if(same(R[i].perm,p)) r=&R[i]; }
  closedir(d); return r; }
static void due(u64 t){ if(t<next_due) next_due=t; }
static void report(struct out*o){   // tell our kernel what became of a frame it sent
  struct msg m; u8 info[8]; memcpy(info,o->info,8); if(o->acked){ info[1]=1; for(int i=2;i<8;i+=2) info[i]=0xff; }
  begin(&m,family,C_TX_INFO,NLM_F_ACK); put(&m.n,A_TRANSMITTER,o->tx,6); put32(&m.n,A_FLAGS,o->flags|(o->acked?F_ACKED:0)); put32(&m.n,A_SIGNAL,o->signal); put(&m.n,A_TX_INFO,info,8); put(&m.n,A_COOKIE,&o->cookie,8);
  Q[m.n.nlmsg_seq%4096]=(struct seq){S_STATUS,m.n.nlmsg_seq,o->id,0}; o->state=REPORT; o->due=now()+1000; due(o->due); send(nl,&m,m.n.nlmsg_len,0); }
static void from_card(struct nlattr**a){
  if(!a[A_TRANSMITTER]||!a[A_FRAME]||!a[A_COOKIE]||!a[A_TX_INFO]||!a[A_FLAGS]||!a[A_FREQ]) return;
#define D(x) ((char*)a[x]+NLA_HDRLEN)
  struct radio*r=by_id((u8*)D(A_TRANSMITTER)); u8*f=(u8*)D(A_FRAME); int len=a[A_FRAME]->nla_len-NLA_HDRLEN; if(!r||len<10||len>MAXFRAME) return;
  struct out*o=&O[nextid%1024]; if(o->state==WAIT){ o->acked=0; report(o); }
  memset(o,0,sizeof*o); o->id=nextid++; memcpy(o->tx,r->id,6); memcpy(o->info,D(A_TX_INFO),8); memcpy(&o->flags,D(A_FLAGS),4); memcpy(&o->cookie,D(A_COOKIE),8); o->signal=r->signal;
  int unicast=!(f[4]&1)&&!(o->flags&F_NO_ACK); u32 fr; memcpy(&fr,D(A_FREQ),4); n_out++;
  send_link(L_FRAME,unicast,o->id,fr,r->signal,f,len);
  if(!unicast||last_hello+3000<now()) report(o); else { o->state=WAIT; o->due=now()+1000; due(o->due); } }
static void inject(struct radio*r,const struct link*h,const u8*f){
  struct msg m; begin(&m,family,C_FRAME,NLM_F_ACK); put(&m.n,A_RECEIVER,r->id,6); put(&m.n,A_FRAME,f,h->len);
  int data=(f[0]&0x0c)==8; put32(&m.n,A_RX_RATE,data?(h->freq<3000?11:7):0); put32(&m.n,A_SIGNAL,h->signal); put32(&m.n,A_FREQ,h->freq);
  Q[m.n.nlmsg_seq%4096]=(struct seq){h->ok?S_INJECT:S_NONE,m.n.nlmsg_seq,h->id,r->signal}; send(nl,&m,m.n.nlmsg_len,0); n_in++; }
static void from_air(const struct link*h,const u8*f){
  if(h->type==L_HELLO) last_hello=now();
  else if(h->type==L_ACK){ struct out*o=&O[h->id%1024]; if(o->state==WAIT&&o->id==h->id){ o->acked=h->ok; if(h->ok) o->signal=h->signal; report(o); } }
  else if(h->type==L_FRAME&&h->len>=10){
    if(f[4]&1){ for(int i=0;i<nr;i++) inject(&R[i],h,f); return; }
    struct radio*r=owner(f+4); if(r) inject(r,h,f); else if(h->ok) send_link(L_ACK,0,h->id,0,0,"",0); } }
static void read_port(void){
  static u8 b[1<<17]; static size_t n; ssize_t g;
  while((g=read(port,b+n,sizeof b-n))>0){ n+=g; size_t p=0;
    while(n-p>=sizeof(struct link)){ struct link h; memcpy(&h,b+p,sizeof h);
      if(h.magic!=MAGIC||h.len>MAXFRAME){ p++; continue; }                    // resynchronise after a cut stream (saved and restored machines)
      if(n-p<sizeof h+h.len) break;
      if((sum(&h,offsetof(struct link,sum))^sum(b+p+sizeof h,h.len))!=h.sum){ p++; continue; }
      from_air(&h,b+p+sizeof h); p+=sizeof h+h.len; }
    memmove(b,b+p,n-p); n-=p; } }
static void read_kernel(void){
  static char b[65536]; for(int k=0;k<64;k++){ int len=recv(nl,b,sizeof b,MSG_DONTWAIT); if(len<=0) return;
    for(struct nlmsghdr*h=(void*)b;NLMSG_OK(h,(unsigned)len);h=NLMSG_NEXT(h,len)){
      if(h->nlmsg_type==NLMSG_ERROR){ struct nlmsgerr*e=NLMSG_DATA(h); struct seq*q=&Q[e->msg.nlmsg_seq%4096]; if(q->kind==S_NONE||q->seq!=e->msg.nlmsg_seq) continue;
        if(q->kind==S_INJECT) send_link(L_ACK,e->error==0,q->id,0,q->signal,"",0);
        else { struct out*o=&O[q->id%1024]; if(o->id==q->id&&o->state==REPORT){ if(e->error&&o->retries<4){ o->retries++; n_retry++; o->due=now()+2; due(o->due); } else o->state=FREE; } } // the kernel may not have filed the frame yet: try again
        q->kind=S_NONE; continue; }
      if(h->nlmsg_type!=family) continue;
      struct genlmsghdr*g=NLMSG_DATA(h); struct nlattr*a[32]={0},*t=(void*)((char*)g+GENL_HDRLEN); int l=h->nlmsg_len-NLMSG_LENGTH(GENL_HDRLEN);
      while(l>=NLA_HDRLEN&&t->nla_len>=NLA_HDRLEN&&t->nla_len<=l){ int y=t->nla_type&NLA_TYPE_MASK; if(y<32) a[y]=t; l-=NLA_ALIGN(t->nla_len); t=(void*)((char*)t+NLA_ALIGN(t->nla_len)); }
      if(g->cmd==C_FRAME) from_card(a);
      else if((g->cmd==C_ADD_MAC||g->cmd==C_DEL_MAC)&&a[A_TRANSMITTER]&&a[A_RECEIVER]){ struct radio*r=by_id((u8*)D(A_TRANSMITTER)); if(r) (g->cmd==C_ADD_MAC?mac_add:mac_del)(r,(u8*)D(A_RECEIVER)); } } } }
static void timers(u64 t){ next_due=~0ull; for(int i=0;i<1024;i++){ struct out*o=&O[i]; if(o->state==FREE) continue;
    if(o->due>t){ due(o->due); continue; }
    if(o->state==WAIT){ o->acked=0; n_lost++; report(o); } else if(o->retries&&o->retries<=4) report(o); else o->state=FREE; } }

// Registers with the driver, creates the cards that are missing and hides hwsim0. Done at the start and again whenever the driver was unloaded and loaded.
static void setup(void){
  struct msg m; u16 id=0; begin(&m,GENL_ID_CTRL,CTRL_CMD_GETFAMILY,NLM_F_ACK); put(&m.n,CTRL_ATTR_FAMILY_NAME,"MAC80211_HWSIM",15); ask(nl,&m.n,CTRL_ATTR_FAMILY_ID,&id,2);
  if(!id) return;                                                             // driver not loaded: no card, as on a real machine
  family=id; begin(&m,family,C_REGISTER,NLM_F_ACK); int e=ask(nl,&m.n,0,0,0); if(e<0) fprintf(stderr,"register: %s\n",strerror(-e));
  for(int i=0;i<nr;i++){ struct radio*r=&R[i]; if(card_find(r)) continue; r->nmac=0;
    begin(&m,family,C_NEW_RADIO,NLM_F_ACK); put(&m.n,A_PERM_ADDR,r->perm,6); put32(&m.n,A_CHANNELS,1); put32(&m.n,A_IFTYPES,1<<2|1<<3);  // client, access point
    e=ask(nl,&m.n,0,0,0); if(e<0||!card_find(r)) fprintf(stderr,"card %d: %s\n",i,strerror(e<0?-e:ENODEV)); }
  // hwsim0 is a listening device of the simulator, not a card. Put it out of sight in this program's own network namespace.
  struct { struct nlmsghdr n; struct ifinfomsg i; char b[128]; } l={.n={.nlmsg_len=NLMSG_LENGTH(sizeof(struct ifinfomsg)),.nlmsg_type=RTM_NEWLINK,.nlmsg_flags=NLM_F_REQUEST|NLM_F_ACK,.nlmsg_seq=seqno++}};
  put(&l.n,IFLA_IFNAME,"hwsim0",7); put32(&l.n,IFLA_NET_NS_PID,getpid()); e=ask(rt,&l.n,0,0,0); if(e<0&&e!=-ENODEV) fprintf(stderr,"hiding hwsim0: %s\n",strerror(-e)); }

int main(int c,char**v){
  if(c<2){ fprintf(stderr,"usage: airlink PORTNAME [ADDRESS[@dBm]...]\n"); return 2; }
  open_port(v[1]); if(c<3) return 0;
  for(int i=2;i<c&&nr<4;i++){ struct radio*r=&R[nr++]; char*s=strchr(v[i],'@'); r->signal=s?atoi(s+1):-45; if(!hexmac(v[i],r->perm)){ fprintf(stderr,"bad address %s\n",v[i]); return 2; } }
  if(system("exec /sbin/modprobe mac80211_hwsim radios=0")) fprintf(stderr,"the driver mac80211_hwsim did not load: no card until somebody loads it\n");
  nl=nlopen(NETLINK_GENERIC); int big=8<<20; setsockopt(nl,SOL_SOCKET,SO_RCVBUFFORCE,&big,sizeof big);
  rt=nlopen(NETLINK_ROUTE);  // never closed: it has the same netlink port number as "nl", and the driver takes the closing of either as the end of this program
  if(unshare(CLONE_NEWNET)) perror("network namespace for hwsim0");                                         // the sockets above still belong to the machine's own network
  setup();
  char*ns=getenv("NOTIFY_SOCKET"); if(ns){ struct sockaddr_un a={.sun_family=AF_UNIX}; strncpy(a.sun_path,ns,sizeof a.sun_path-1); int l=offsetof(struct sockaddr_un,sun_path)+strlen(ns); if(*ns=='@') a.sun_path[0]=0; int s=socket(AF_UNIX,SOCK_DGRAM|SOCK_CLOEXEC,0); sendto(s,"READY=1",7,0,(void*)&a,l); close(s); }
  u64 hello=0,hup=0,stat=now();
  for(;;){ u64 t=now(); if(t>=hello){ send_link(L_HELLO,0,0,0,0,"",0); hello=t+1000; for(int i=0;i<nr;i++) if(!card_find(&R[i])){ setup(); break; } }
    if(t>=next_due) timers(t);
    if(getenv("AIRLINK_STATS")&&t>=stat){ fprintf(stderr,"out %lu in %lu lost %lu late %lu other side %s\n",n_out,n_in,n_lost,n_retry,last_hello+3000>t?"there":"gone"); stat=t+10000; }
    if(olen&&t>=hup) flush_port();
    u64 w=hello<next_due?hello:next_due; int ms=w>t?(int)(w-t):0; if(hup>t&&(int)(hup-t)<ms) ms=hup-t;
    struct pollfd p[2]={{nl,POLLIN,0},{hup>t?-1:port,POLLIN|(olen?POLLOUT:0),0}}; if(poll(p,2,ms)<0&&errno!=EINTR) die("poll");
    if(p[0].revents) read_kernel();
    if(p[1].revents&POLLIN) read_port();
    if(p[1].revents&POLLHUP){ hup=now()+200; olen=0; } } }                    // the other machine is not connected: look again soon
