# Five zombie-apocalypse stories, each built on a different viral hook format.
STORIES = {
 "bracelet": dict(
  title="THE RED BRACELET", voice="am_michael", music="sad",
  hook="Zombies won't touch you if you wear a red bracelet...",
  scenes=[
   ("hook",    ["In this world, zombies won't touch anyone wearing a red bracelet.", "The problem is, every family only gets one."]),
   ("family",  ["Ours went to my little brother, Sam. He was six.", "Every night, Mom and I boarded up the windows, while Sam slept like nothing could ever hurt him."]),
   ("break",   ["Then one night, the boards cracked.", "Mom shoved me into the closet and whispered, don't make a sound."]),
   ("closet",  ["Through the crack in the door, I watched the horde walk right past Sam.", "And straight toward Mom."]),
   ("morning", ["In the morning, Sam held his bracelet out to me.", "He said, I don't want it if you don't have one."]),
   ("reveal",  ["That's when I saw the bite on his arm. It was days old.", "The zombies never ignored Sam because of the bracelet.", "They ignored him because he was already one of them."]),
  ],
  sfx=[("groan", "hook", 0, 0.5), ("crack", "break", 0, 0.2), ("crack", "break", 0, 0.9), ("heartbeat", "closet", 0, 0.0),
       ("groan", "closet", 0, 0.8), ("sting", "reveal", 2, 0.0)],
 ),
 "think": dict(
  title="WHAT THEY THINK", voice="af_heart", music="sad",
  hook="I can hear what zombies are thinking...",
  scenes=[
   ("hook",    ["Ever since the outbreak, I can hear what zombies are thinking.", "Most of them only think one word.", "Hungry."]),
   ("corner",  ["Three weeks ago, I got cornered behind a pharmacy.", "Twenty of them. One of me."]),
   ("voice",   ["Then I heard a thought I had never heard before.", "Don't hurt her."]),
   ("shield",  ["One of them was standing between me and the horde, arms wide, holding them back.", "He was wearing my dad's jacket."]),
   ("flash",   ["Dad went out for medicine in the first week of the outbreak.", "He promised he'd be right back."]),
   ("wall",    ["Now I live behind the wall of the safe zone.", "But every night, one voice still finds me through all the noise.", "Goodnight, kiddo."]),
  ],
  sfx=[("groan", "hook", 0, 0.3), ("groan", "corner", 1, 0.0), ("sting", "voice", 1, 0.0), ("groan", "shield", 0, 0.5)],
 ),
 "immune": dict(
  title="IMMUNE", voice="am_puck", music="dark",
  hook="Zombies won't attack me. There's a catch.",
  scenes=[
   ("hook",    ["I'm the only person in the world that zombies won't attack.", "Sounds like a superpower, right?", "There's a catch."]),
   ("school",  ["Last winter, I found a group of survivors hiding in an old school.", "They gave me food and a place to sleep.", "For the first time in a year, I wasn't alone."]),
   ("cough",   ["A week later, Jonah started coughing.", "Then Priya. Then everyone."]),
   ("turned",  ["Nobody had been bitten. Nobody had gone outside.", "The only new thing in that school, was me."]),
   ("road",    ["I'm not immune. I'm the carrier.", "So now, I walk alone."]),
   ("knock",   ["Last night, a little girl knocked on my door, begging for help.", "I told her to run.", "Then she whispered, they don't chase me either."]),
  ],
  sfx=[("groan", "hook", 0, 0.2), ("cough", "cough", 0, 1.2), ("cough", "cough", 1, 0.2), ("sting", "turned", 1, 0.6),
       ("knock", "knock", 0, 0.3), ("sting", "knock", 2, 0.9)],
 ),
 "lottery": dict(
  title="THE LOTTERY", voice="af_bella", music="dark",
  hook="Every full moon, we sacrifice one person...",
  scenes=[
   ("hook",    ["In our town, every full moon, the horde gathers at the gate.", "And every full moon, we send one person outside to lead them away."]),
   ("jar",     ["We pick by drawing names from a jar.", "Nobody has ever come back."]),
   ("name",    ["Tonight, the mayor read out my little sister's name.", "I snatched the paper from his hand and shouted that it was mine."]),
   ("run",     ["They opened the gate. I lit a flare and ran.", "The horde followed me into the forest. I ran all night."]),
   ("town",    ["At sunrise, I found a town. No walls. No zombies.", "And everyone who had ever been chosen was there. Alive."]),
   ("truth",   ["An old woman smiled at me and said,", "The walls were never built to keep the zombies out.", "They were built to keep you in."]),
  ],
  sfx=[("groan", "hook", 0, 0.3), ("heartbeat", "name", 0, 0.0), ("creak", "run", 0, 0.1), ("hiss", "run", 0, 1.6),
       ("steps", "run", 1, 0.0), ("birds", "town", 0, 0.0), ("sting", "truth", 2, 0.0)],
 ),
 "333": dict(
  title="3:33", voice="am_fenrir", music="dark",
  hook="Every night at 3:33, the zombies stop.",
  scenes=[
   ("hook",    ["Every night at three thirty-three, the zombies stop.", "All of them. They turn and face the same direction."]),
   ("roof",    ["Nobody knows why. Most people just sleep through it.", "Last night, I followed them."]),
   ("walk",    ["I walked for an hour, past thousands of them, frozen in place.", "All staring the same way."]),
   ("building", ["I followed their eyes across the whole city.", "Until I realized where they were pointing.", "My building. My window."]),
   ("window",  ["And in my window, someone was standing there, watching them back.", "Someone wearing my clothes."]),
   ("turn",    ["At three thirty-four, every zombie in the city turned around.", "And looked at me."]),
  ],
  sfx=[("tick", "hook", 0, 0.0), ("heartbeat", "walk", 0, 0.0), ("sting", "building", 2, 0.0), ("heartbeat", "window", 0, 0.0),
       ("groan", "turn", 0, 1.2), ("sting", "turn", 1, 0.0)],
 ),
}
ORDER = ["bracelet", "think", "immune", "lottery", "333"]

from stories2 import STORIES2
STORIES.update(STORIES2)
