# How to write a kind of fault

One Python file per kind. `toy/address.py` shows the smallest one. It is run by `host/check_kind.py KIND.py FORM CASE` inside the locked-down container:
`host/run_in_container.sh DISKS check_kind.py /src/FOLDER/KIND.py laptop 0`

    KIND = dict(
      id='short-name', family='Address', person=False,       # person=True: only a person can solve it
      lasting=True,                                          # True: written to the disk, then the target restarts. False: set in memory after the restart
      cause='one sentence: what is wrong',
      source=dict(url='https://…', date='2021-03-04', symptom='what the real person saw, in short'),
      forms=['laptop','wifi','server'],                      # where it makes sense
      requests=['…'],                              # person=True only: ids from list/requests.json that count as right
      outside='one sentence: which fact or act lies outside the machine')   # person=True only
    def draw(r, form, i): return {}        # values drawn with the random source r for case i (0 to 5). Key 'world' changes the world, 'security' the Wi-Fi security
    def setup(c): ...                      # optional: part of the HEALTHY machine, before the break
    def break_(c): ...                     # breaks it. Leave no words in files that give it away; write files with c.put(), which keeps the old date
    def person(c): ...                     # person=True only: what the person does (on the machine or in the world)
    def repairs(c): return [ [ ['command 1','command 2'], ['command 3'] ], … ]   # known repairs. Each is a list of steps, each step one to three linked commands from list/commands.json

`c` offers: `c.t(cmd)` root shell on the target, `c.w(cmd)` root shell in the world, `c.put(path,text,mode)`, `c.world_set(key=value)` (keys of `world/setup.py`; `extra=[shell lines]`,
`dnsmasq=[lines]`), `c.pair.ap(...)`, `c.pair.cable(False)`, `c.card`, `c.netname`, `c.ssid`, `c.password`, `c.host`, `c.net` (drawn network), `c.vals` (your drawn values), `c.form`, `c.rng`.

A false alarm (healthy case) has `healthy=True` in KIND and a `complaint` sentence: the machine is online, one thing outside is not.
