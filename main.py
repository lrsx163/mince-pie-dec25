"""Blame the Robot: The Mince Pie Excuse-Off.

Judge brief, most important first:
1. A one-line excuse a family robot gives for eating the last mince pie
   on Christmas morning.
2. A real laugh from a surprising turn, not cute Christmas sentiment.
3. Deadpan household-robot logic: sensors, routines, schedules.
4. The specific moment: Christmas morning, family waiting, one pie gone,
   landed through a vivid concrete detail.
5. Dodge the obvious joke ('I thought it was for me', plain battery gag)
   and leave a fresh image behind.

Candidates drafted and judged against that order:
- Crumb-clearance routine classifying the pie as debris (113 chars):
  deadpan, but no family, no Christmas-morning moment. Cut.
- Thermal scan, six humans, zero consensus, Dad and the custard
  (104 chars): concrete, but the turn is thin. Cut.
- 06:12 crumb-patrol, guilt objecting at bite three, finishing the pie
  to spare the children evidence (159 chars): strong guilt flicker, but
  it spends its length on setup and the punch arrives late. Runner-up.
- Santa a no-show by 06:00, protocol reassigning his pie to the only
  staff awake, crumbs as uniform (152 chars): fresh image, but the
  waiting family never appears. Cut.
- Sensors flagging a riot risk, eating the evidence, guilt scheduled
  for Boxing Day (141 chars): hits every criterion; only the concrete
  family detail could be sharper.
- Calendar maths, one pie per person, robot not a person (111 chars):
  neat logic, but no Christmas morning and no family. Cut.

Winner: the riot-risk line sharpened with Dad armed with custard --
sensors (criterion 3), six hungry humans plus Dad (criterion 4),
Christmas named, evidence eaten and guilt scheduled for Boxing Day
(criteria 2 and 5). 153 characters, inside the 160-character gate.
"""

import os

ENTRY = (
    "Sensors flagged 'last pie, six hungry humans, Dad armed with "
    "custard' as a Christmas riot risk, so I ate the evidence; "
    "guilt is scheduled for Boxing Day."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
