# How to write a kind of fault

One Python file per kind, in a private folder outside this repository. It is run by `host/check_kind.py` inside the locked-down container, always through the queue:

    KINDS_DIR=your/private/folder host/slot.sh host/run_in_container.sh DISKS check_kind.py /kinds/FILE.py laptop 0 [quick]

`DISKS` is the folder that `build_images.sh` wrote. `laptop 0` is the form of the machine and the number of the case. `quick` leaves out the three-minute wait and the restart of the services.
`toy/healthy.py` is the smallest example: a healthy machine.

**When a kind counts:** one full run in its most natural form passes every rule, and one quick run passes in each other form it names. For a repairable kind, at least one known repair must also fit into
20 steps and 3 repair tries. If the list of commands can't express a repair, the kind stays in and is labelled.

**Known repairs** go through the same filter as every contender. An address, gateway or name must have been shown by a read-only command earlier in the same repair, so put those looks first.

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
