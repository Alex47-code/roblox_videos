# Week 2 stories (approved in plan.md). Narration must match plan.md word for word.
# Extra keys: speed (tts), caps ("chunk" | "word"), end_q (end-card question), end_sub (small line under it),
# hook_sub (small line under hook banner), banner_col.
STORIES2 = {
 "p2a": dict(
  title="RED BRACELET", voice="am_michael", music="sad", speed=1.08,
  hook="My brother still laughs. Zombies don't laugh.", hook_sub="THE RED BRACELET · PART 2",
  end_q="Would you hide him... or tell the guards?", end_sub="PART 3? COMMENT BELOW",
  scenes=[
   ("hook",  ["Part two of The Red Bracelet. My little brother Sam has a bite that's days old.", "And he still laughs. Zombies don't laugh."]),
   ("sleeve", ["So I told no one. I hid his arm under a long sleeve, every single day."]),
   ("gate",  ["Then the safe zone started checking everyone at the gate. Sleeves up, one by one."]),
   ("swap",  ["Sam pulled the red bracelet off his wrist and pushed it onto mine.", "He said, they'll let you in. Not me."]),
   ("walk",  ["Before I could grab him, he walked out toward the horde.", "And the horde stepped aside for him. Like he was their king."]),
   ("wait",  ["Last night, the whole horde stopped at our gate. Silent.", "Like someone told them to wait."]),
  ],
  sfx=[("heartbeat", "gate", 0, 0.0), ("groan", "walk", 0, 0.8), ("steps", "walk", 1, 0.0), ("sting", "wait", 1, 0.0)],
 ),
 "d8": dict(
  title="THEORY OR TRUTH?", voice="am_fenrir", music="dark", speed=1.18, caps="word",
  hook="SPOILER WARNING", hook_sub="AVENGERS: DOOMSDAY ENDING", banner_col=(255, 210, 40),
  end_q="Theory or truth?", end_sub="TELL ME BELOW",
  scenes=[
   ("warning",   ["Spoiler warning. Avengers: Doomsday's ending, explained."]),
   ("unmask",    ["In the final fight, Thor breaks Doom's mask.", "And the face underneath looks exactly like Tony Stark."]),
   ("line",      ["Then Doom says the line everyone is talking about.", "He has killed thousands of Starks."]),
   ("who",       ["So is Doom just an evil Tony? Kevin Feige keeps saying no.", "Doom insists he is Victor Von Doom."]),
   ("theory",    ["The biggest fan theory: across the multiverse, Tony Stark is the one mind that could beat Doom.", "So Doom hunts every version of him, world by world, before he can become Iron Man."]),
   ("graveyard", ["Picture a graveyard of Starks that never ends."]),
   ("pod",       ["But in the final scene, a pod marked Stark Solutions crash-lands.", "And inside is a Tony Stark that Doom missed."]),
   ("end",       ["Which means Secret Wars could be Doom against the one Stark who got away."]),
  ],
  sfx=[("sting", "warning", 0, 0.0), ("crack", "unmask", 0, 1.4), ("sting", "line", 1, 0.0), ("hiss", "theory", 0, 0.0),
       ("crack", "pod", 0, 2.2), ("tick", "pod", 1, 0.0), ("sting", "end", 0, 1.5)],
 ),
 "p2b": dict(
  title="WHAT THEY THINK", voice="af_heart", music="sad", speed=1.08,
  hook="Last night, Dad's voice said something new...", hook_sub="I HEAR ZOMBIE THOUGHTS · PART 2", banner_col=(255, 200, 120),
  end_q="Would you open the gate?", end_sub="PART 3? COMMENT BELOW",
  scenes=[
   ("hook",     ["Part two. Every night, Dad's voice says goodnight to me through the noise.", "Last night, it said something new."]),
   ("message",  ["Open the gate, kiddo. I'm not alone."]),
   ("wall",     ["I climbed the wall. Below me, Dad stood in front of a hundred zombies.", "All of them perfectly still."]),
   ("thoughts", ["And for the first time, I heard all of them at once.", "Not hungry. Just one word, over and over. Home."]),
   ("families", ["They weren't attacking the safe zone.", "They were coming back to the families they left behind."]),
   ("guns",     ["Then the guards raised their rifles.", "And I had three seconds to decide."]),
  ],
  sfx=[("sting", "message", 0, 0.0), ("groan", "wall", 1, 0.0), ("heartbeat", "guns", 0, 0.5), ("tick", "guns", 1, 0.4), ("sting", "guns", 1, 1.8)],
 ),
}

# D-stories week 2 (plan.md D3, D1). Narration matches plan.md word for word.
STORIES2.update({
 "d3": dict(
  title="RATE IT", voice="af_heart", music="light", speed=1.12, caps="word",
  hook="DOOMSDAY IN 60 SECONDS", hook_sub="NO SPOILERS", banner_col=(255, 215, 60),
  end_q="Seen it? Rate it 1 to 10", end_sub="TELL ME BELOW",
  scenes=[
   ("hook",      ["Avengers: Doomsday in sixty seconds. No spoilers."]),
   ("release",   ["It hit cinemas on December eighteenth, directed by the Russo brothers, the duo behind Infinity War and Endgame."]),
   ("doom",      ["The big shock: Robert Downey Junior is back. But not as Iron Man. He plays the villain, Doctor Doom."]),
   ("crossover", ["It's the biggest crossover yet. The Avengers, the Fantastic Four, the Thunderbolts, and even the original X-Men."]),
   ("part",      ["And it's only part one. The story continues in Avengers: Secret Wars, planned for December twenty twenty-seven."]),
   ("critics",   ["Critics are split. It became the first Avengers movie ever rated rotten on Rotten Tomatoes at release."]),
   ("dune",      ["It also opened the same weekend as Dune: Part Three, so fans are calling it Dunesday."]),
  ],
  sfx=[("tick", "hook", 0, 0.0), ("sting", "doom", 0, 3.6), ("crack", "critics", 0, 2.4), ("sting", "dune", 0, 3.2)],
 ),
 "d1": dict(
  title="SPOIL IT", voice="am_puck", music="sneaky", speed=1.1, caps="word", part1=True,
  hook="SPOIL IT AND YOU VANISH AT MIDNIGHT", hook_sub="IN THIS TOWN...", banner_col=(150, 225, 255),
  end_q="Would you have nodded?",
  scenes=[
   ("hook",    ["In this town, if you spoil Avengers: Doomsday, you vanish at midnight.", "Nobody knows who made the rule. It just works."]),
   ("leo",     ["My best friend Leo saw it on opening night.", "The next morning, he came to school with tape over his mouth."]),
   ("bribes",  ["People begged him. They offered money, pizza, a whole year of homework.", "Someone even offered him their dog. Leo just shook his head."]),
   ("trick",   ["At lunch, Max tried to trick him. He whispered, just nod. Does everyone make it out alive?", "Leo's head moved. Barely."]),
   ("silence", ["The whole cafeteria went silent. Did that count?", "We waited all day for midnight."]),
   ("window",  ["At eleven fifty-nine, I looked out my window.", "Leo was standing in the street, holding a sign with one word on it."]),
   ("gone",    ["Before I could read it, the clock hit midnight.", "And the street was empty."]),
  ],
  sfx=[("hiss", "hook", 0, 2.6), ("sting", "trick", 1, 0.0), ("tick", "window", 0, 0.0), ("heartbeat", "window", 1, 0.0), ("sting", "gone", 1, 0.0)],
 ),
})

# Week 2, Wed 23 (plan.md D5, D1-P2). Narration matches plan.md word for word.
STORIES2.update({
 "d5": dict(
  title="MULTIVERSE", voice="am_fenrir", music="mystery", speed=1.08, caps="word", part1=True,
  hook="EVERY VERSION OF ME MOVED IN", hook_sub="IN THIS WORLD...", banner_col=(200, 150, 255),
  end_q="Which version of you would show up?",
  scenes=[
   ("hook",     ["In this world, every time the multiverse cracks, another version of you moves into your house."]),
   ("sky",      ["Last week, the sky over our town split open like glass."]),
   ("knock",    ["That night, someone knocked. It was me. Older. With a scar and a robot arm."]),
   ("warning",  ["He said, I'm from a world where we lost. Don't make my mistakes."]),
   ("more",     ["The next night, another me arrived. Then another. A rich one. A cowboy one.", "One who was a cat, somehow."]),
   ("bathroom", ["Soon there were eleven of me fighting over the bathroom."]),
   ("whisper",  ["Then the older me pulled me aside and whispered, count again."]),
   ("count",    ["I counted. Eleven versions, plus me. Twelve chairs at dinner.", "But only eleven shadows."]),
  ],
  sfx=[("crack", "hook", 0, 1.2), ("crack", "sky", 0, 1.0), ("knock", "knock", 0, 0.0), ("sting", "knock", 0, 1.3),
       ("steps", "bathroom", 0, 0.0), ("hiss", "whisper", 0, 1.8), ("heartbeat", "count", 0, 1.0), ("sting", "count", 1, 0.3)],
 ),
 "d1p2": dict(
  title="BEHIND", voice="am_puck", music="dark", speed=1.1, caps="word",
  hook="HIS SIGN WAS ON MY DOORSTEP", hook_sub="SPOIL IT, YOU VANISH · PART 2", banner_col=(150, 225, 255),
  end_q="Part 3? Comment BEHIND", end_sub="WHAT WOULD YOU DO?",
  scenes=[
   ("hook",    ["Part two. Leo vanished at midnight, holding a sign.", "The next morning, the sign was on my doorstep."]),
   ("sign",    ["It said one word. Behind."]),
   ("school",  ["At school, nobody remembered Leo. His desk was gone. His name was gone."]),
   ("max",     ["Only Max remembered. And Max looked terrified."]),
   ("confess", ["He said, Leo didn't spoil anything. I did. I asked the question."]),
   ("behind",  ["Then Max went pale, and pointed over my shoulder.", "Behind."]),
  ],
  sfx=[("sting", "hook", 1, 0.2), ("sting", "sign", 0, 1.2), ("heartbeat", "max", 0, 0.0), ("hiss", "confess", 0, 0.5),
       ("heartbeat", "behind", 0, 0.0), ("sting", "behind", 1, 0.0)],
 ),
})

# Week 2, Thu 24 (plan.md N3, D2). Narration matches plan.md word for word.
STORIES2.update({
 "n3": dict(
  title="SANTA", voice="af_sky", music="warm", speed=1.06,
  hook="Santa skips ONE house on our street. Ours.", hook_sub="EVERY CHRISTMAS...", banner_col=(255, 235, 140),
  end_q="Who would you want at your door?", end_sub="TELL ME BELOW",
  scenes=[
   ("hook",    ["Every Christmas, Santa visits every house on our street.", "Except ours."]),
   ("letters", ["Every year, my little sister writes him a letter. Every year, nothing."]),
   ("stayup",  ["This year, I stayed up to catch him. At midnight, I heard bells on the roof."]),
   ("chimney", ["I climbed out the window just in time to see him look down our chimney, smile,", "and fly away."]),
   ("letter",  ["He left an envelope on the roof. It said:"]),
   ("note",    ["Your dad asked me to skip your house this year.", "He wanted to bring your presents himself. He just needed a little more time to get home."]),
   ("dad",     ["Dad has been working on a ship on the other side of the world for two years."]),
   ("door",    ["Then, downstairs, the doorbell rang.", "And my sister screamed louder than I've ever heard her."]),
  ],
  sfx=[("bells", "hook", 0, 0.4), ("tick", "stayup", 0, 0.0), ("bells", "stayup", 0, 2.6), ("bells", "chimney", 1, 0.0),
       ("paper", "letter", 0, 0.6), ("doorbell", "door", 0, 1.2), ("cheer", "door", 1, 0.9)],
 ),
 "d2": dict(
  title="EXCEPT ME", voice="am_michael", music="light", speed=1.0, caps="word",
  hook="EVERYBODY SAW IT. EXCEPT ME.", hook_sub="IN THIS TOWN...", banner_col=(255, 225, 90),
  end_q="Watch it or keep sorting socks?", end_sub="TELL ME BELOW",
  scenes=[
   ("hook",    ["In this town, everybody went to see Avengers: Doomsday this weekend.", "Except me."]),
   ("family",  ["My mom went. My dad went. My grandma went twice."]),
   ("dog",     ["My dog went. I still don't know how."]),
   ("cinema",  ["The cinema sold out so hard, they sold tickets to the parking lot.", "People watched it through the window."]),
   ("mayor",   ["The mayor closed City Hall for two days."]),
   ("teacher", ["My teacher cancelled homework because, quote, I need time to process."]),
   ("socks",   ["Me? I stayed home and sorted my socks. By color. Then by mood."]),
   ("whisper", ["Now when I walk down the street, people stop, look at me, and whisper,", "he doesn't know."]),
   ("know",    ["Know what? What happened? Somebody tell me.", "Actually, no. Don't."]),
  ],
  sfx=[("sting", "hook", 1, 0.0), ("steps", "family", 0, 0.0), ("tick", "mayor", 0, 0.3), ("hiss", "whisper", 1, 0.0), ("sting", "know", 1, 0.0)],
 ),
})

# Week 2, Fri 25 (plan.md D7, P2-C). Narration matches plan.md word for word.
STORIES2.update({
 "d7": dict(
  title="CINEMA RULES", voice="af_bella", music="light", speed=1.08, caps="word",
  hook="6 RULES FOR A PACKED CINEMA", hook_sub="AVENGERS: DOOMSDAY", banner_col=(255, 205, 70),
  end_q="What's your cinema rule?", end_sub="TELL ME BELOW",
  scenes=[
   ("hook",  ["How to survive watching Avengers: Doomsday in a packed cinema."]),
   ("rule1", ["Rule one. Never sit next to the guy who explains every cameo out loud."]),
   ("rule2", ["Rule two. Bring tissues. Not for you. For the grown man next to you."]),
   ("rule3", ["Rule three. If someone gasps behind you, do not turn around.", "You'll see their phone. And the spoiler."]),
   ("rule4", ["Rule four. Buy double snacks. Your friends will just try one."]),
   ("rule5", ["Rule five. Don't run out when the credits start. Real fans wait until the very end. Just in case."]),
   ("rule6", ["And rule six. On the way out, don't say a word.", "Someone in that line hasn't seen it yet."]),
  ],
  sfx=[("sting", "hook", 0, 0.0), ("tick", "rule1", 0, 1.0), ("hiss", "rule3", 0, 2.0), ("sting", "rule3", 1, 0.0),
       ("steps", "rule5", 0, 1.5), ("cheer", "rule5", 0, 4.2), ("sting", "rule6", 1, 0.0)],
 ),
 "p2c": dict(
  title="IMMUNE", voice="am_puck", music="dark", speed=1.05,
  hook="The zombies don't chase her either.", hook_sub="ZOMBIES WON'T ATTACK ME · PART 2", banner_col=(170, 220, 255),
  end_q="Would you go to the dam?", end_sub="PART 3? COMMENT BELOW",
  scenes=[
   ("hook",  ["Part two of Immune. The girl at my door said the zombies don't chase her either.", "Her name was Mia."]),
   ("walk",  ["Two carriers, staying away from everyone, means nobody else gets sick.", "So we walked north together. Where nobody lives anymore."]),
   ("radio", ["On the tenth day, Mia found an old radio.", "A voice said, carriers, come to the dam. We have a cure."]),
   ("smile", ["Mia smiled for the first time since I met her."]),
   ("doubt", ["But something was wrong. The voice sounded like it was reading.", "And behind it, very quietly, someone was coughing."]),
  ],
  sfx=[("groan", "hook", 0, 1.0), ("steps", "walk", 1, 0.0), ("hiss", "radio", 1, 0.0), ("heartbeat", "doubt", 0, 0.5),
       ("cough", "doubt", 1, 1.6), ("sting", "doubt", 1, 2.4)],
 ),
})

# Week 2, Sat 26 (plan.md N1, P2-D). Narration matches plan.md word for word.
STORIES2.update({
 "n1": dict(
  title="FOUR WISHES", voice="am_echo", music="mystic", speed=1.08,
  hook="A genie gave me 4 wishes. Each one got worse.", hook_sub="EVERY WISH COSTS SOMETHING", banner_col=(255, 210, 90),
  end_q="Which wish would you make first?", end_sub="TELL ME BELOW",
  scenes=[
   ("hook",    ["I found a genie in my grandma's attic.", "He said, you get four wishes. But every wish costs something."]),
   ("rich",    ["Wish one. I wished to be rich.", "The next morning I was. And suddenly, everyone wanted to be my friend."]),
   ("famous",  ["Wish two. I wished to be famous.", "A million followers overnight. And not one person left who'd tell me the truth."]),
   ("liked",   ["Wish three. I wished for everyone to like me.", "And they did. They agreed with everything I said, even when I was wrong."]),
   ("lonely",  ["It was the loneliest week of my life."]),
   ("fourth",  ["So with wish four, I wished to go back. To before I ever found the lamp."]),
   ("smile",   ["The genie smiled. He said, funny. That's exactly what I wished for too."]),
   ("lamp",    ["Then everything went dark. I was inside the lamp.", "And through the glass, I watched him walk downstairs, calling my grandma in my voice."]),
  ],
  sfx=[("sting", "hook", 0, 1.2), ("bells", "hook", 1, 0.0), ("bells", "rich", 0, 1.2), ("cheer", "rich", 1, 1.0),
       ("tick", "famous", 1, 0.0), ("cheer", "liked", 1, 0.5), ("heartbeat", "lonely", 0, 0.0), ("hiss", "fourth", 0, 1.5),
       ("sting", "smile", 0, 2.4), ("crack", "lamp", 0, 0.0), ("steps", "lamp", 1, 0.8), ("sting", "lamp", 1, 3.0)],
 ),
 "p2d": dict(
  title="THE LOTTERY", voice="af_bella", music="dark", speed=1.08,
  hook="The horde was a lie.", hook_sub="EVERY FULL MOON · PART 2", banner_col=(150, 240, 170),
  end_q="Would you go back for your sister?", end_sub="PART 3? COMMENT BELOW",
  scenes=[
   ("hook",   ["Part two of The Lottery. The hidden town told me the truth.", "There are almost no zombies left."]),
   ("mayor",  ["The mayor keeps the horde story alive, so nobody ever leaves.", "Every name he draws is someone who asked too many questions."]),
   ("sister", ["Then I remembered. Next full moon, the jar gets my sister's name again."]),
   ("climb",  ["So I walked back. At night, I climbed the wall", "and dropped a note into the jar. It said, the forest is safe."]),
   ("square", ["In the morning, the whole town read it out loud."]),
   ("name",   ["And the mayor smiled, and read out a new name.", "Mine."]),
  ],
  sfx=[("birds", "hook", 0, 0.0), ("sting", "hook", 1, 0.0), ("groan", "mayor", 0, 0.5), ("heartbeat", "sister", 0, 0.0),
       ("steps", "climb", 0, 0.5), ("paper", "climb", 1, 0.8), ("cheer", "square", 0, 1.0), ("paper", "name", 0, 1.2), ("sting", "name", 1, 0.0)],
 ),
})

STORIES2.update({
 "n6": dict(
  title="FLOOR 13", voice="am_adam", music="eerie", speed=1.04, part1=True,
  hook="My elevator has a button for floor 13. We have 12.", hook_sub="FLOOR 13", banner_col=(170, 255, 150),
  end_q="Would you press the button?", end_sub="",
  scenes=[
   ("hook",      ["My building has twelve floors.", "Last night, the elevator had a button for thirteen."]),
   ("press",     ["I pressed it."]),
   ("hallway",   ["The doors opened onto a hallway exactly like mine. Same carpet. Same flickering light."]),
   ("door",      ["Apartment thirteen B had my welcome mat. My key worked."]),
   ("dinner",    ["Inside, my family was having dinner. Mom, Dad,", "and a girl my age I had never seen in my life."]),
   ("sit",       ["Mom said, sit down, you're late. Your sister saved you a seat."]),
   ("run",       ["The girl stared at me and mouthed one word. Run.", "So I ran. Back to the elevator. Back to twelve."]),
   ("breakfast", ["This morning, Mom set four plates on the table.", "And said, your sister will be down in a minute."]),
  ],
  sfx=[("hum", "hook", 0, 0.0), ("sting", "hook", 1, 0.9), ("ding", "press", 0, 0.5), ("hum", "hallway", 0, 0.3),
       ("steps", "door", 0, 0.0), ("creak", "door", 0, 2.2), ("heartbeat", "dinner", 1, 0.0), ("sting", "sit", 0, 2.6),
       ("sting", "run", 0, 2.2), ("steps", "run", 1, 0.0), ("ding", "run", 1, 2.4), ("birds", "breakfast", 0, 0.0),
       ("steps", "breakfast", 1, 1.4), ("sting", "breakfast", 1, 2.0)],
 ),
})

STORIES2.update({
 "n5": dict(
  title="BISCUIT", voice="af_heart", music="piano", speed=1.0,
  hook="My dog waited at the bus stop for 9 years.", hook_sub="EVERY DAY AT 3:00", banner_col=(255, 255, 255),
  end_q="What's your pet's name?", end_sub="TELL ME BELOW",
  scenes=[
   ("hook",    ["For nine years, my dog Biscuit waited for me at the bus stop. Every day at three."]),
   ("weather", ["Rain, snow, heat. Didn't matter. Three o'clock, he was there, tail going."]),
   ("college", ["When I left for college, Mom said he still went every day.", "He'd sit until dark, then walk home alone."]),
   ("call",    ["Last week, Mom called. Biscuit didn't go to the bus stop.", "He's too old to walk that far now."]),
   ("bus",     ["I took the first bus home. Eleven hours."]),
   ("bench",   ["When I stepped off at three o'clock, he was there.", "Mom had carried him in a blanket and set him on the bench."]),
   ("shoe",    ["His tail moved. Just once. Then he put his head on my shoe, like he always used to."]),
   ("stay",    ["The vet says we have a few good months left.", "I'm staying home for every single one of them."]),
  ],
  sfx=[("birds", "hook", 0, 0.0), ("tick", "hook", 0, 2.5), ("hiss", "weather", 0, 0.0), ("steps", "college", 1, 1.2),
       ("ding", "call", 0, 0.0), ("hum", "bus", 0, 0.0), ("creak", "bench", 0, 1.2), ("birds", "bench", 1, 0.0),
       ("birds", "stay", 1, 0.5)],
 ),
})

STORIES2.update({
 "n7": dict(
  title="GRADE POWERS", voice="am_puck", music="bouncy", speed=1.06,
  hook="Your test score decides your superpower.", hook_sub="IN MY SCHOOL", banner_col=(255, 255, 255),
  end_q="Which grade power would you want?", end_sub="A, B, C OR F?",
  scenes=[
   ("hook",   ["In my school, your test score decides your superpower for the week."]),
   ("powers", ["A means flying. B means super speed.", "C means you turn invisible, but only when nobody is looking. Which is useless."]),
   ("f",      ["I got an F. F means you can talk to furniture."]),
   ("laugh",  ["Everyone laughed. The A kids flew to lunch.", "I walked. With a chair named Gary."]),
   ("exams",  ["But then came exam week. And nobody knows more about exams than the desks.", "They've been under every test for forty years."]),
   ("help",   ["My desk whispered every answer. Gary coached my breathing.", "The pencil sharpener warned me, question twelve is a trick."]),
   ("score",  ["I got the first perfect score in school history."]),
   ("fly",    ["My new power for the week? Flying.", "I miss Gary."]),
  ],
  sfx=[("bells", "hook", 0, 0.2), ("hiss", "powers", 0, 0.3), ("hiss", "powers", 0, 1.6), ("ding", "powers", 1, 2.6),
       ("paper", "f", 0, 0.0), ("sting", "f", 0, 1.3), ("cheer", "laugh", 0, 0.3), ("steps", "laugh", 1, 0.2),
       ("tick", "exams", 0, 0.8), ("creak", "exams", 1, 0.4), ("paper", "help", 0, 0.4), ("ding", "help", 1, 1.6),
       ("cheer", "score", 0, 1.2), ("bells", "score", 0, 1.4), ("hiss", "fly", 0, 1.0), ("creak", "fly", 1, 0.3)],
 ),
 "n9": dict(
  title="THE LIE COUNTER", voice="af_nicole", music="soft", speed=1.0,
  hook="Everyone has a number: how many lies they told today.", hook_sub="IN THIS WORLD", banner_col=(255, 235, 170),
  end_q="Would you want to see everyone's number?", end_sub="",
  scenes=[
   ("hook",    ["In this world, everyone has a number floating above their head.", "How many lies they told today."]),
   ("friends", ["My best friend Ava is always at zero.", "My little brother hits fifty before breakfast."]),
   ("mom",     ["And my mom is always at exactly one. Every day. For a whole year."]),
   ("wonder",  ["I always wondered what that one lie was."]),
   ("phone",   ["Today, I heard her on the phone in the kitchen.", "She kept saying, okay. Okay. I understand."]),
   ("ask",     ["When she hung up, I asked her, Mom, are you okay?"]),
   ("fine",    ["She smiled and said, I'm fine, sweetheart."]),
   ("number",  ["And the number above her head went from zero to one."]),
   ("hug",     ["So I didn't say anything. I just hugged her. For a really long time."]),
  ],
  sfx=[("birds", "hook", 0, 0.0), ("ding", "hook", 1, 0.3), ("ding", "friends", 0, 1.0), ("tick", "friends", 1, 0.3),
       ("tick", "mom", 0, 1.5), ("hum", "phone", 0, 0.5), ("ding", "ask", 0, 0.0), ("heartbeat", "fine", 0, 0.8),
       ("ding", "number", 0, 1.6), ("birds", "hug", 0, 0.5)],
 ),
})

STORIES2.update({
 "n4": dict(
  title="NEW YEAR'S FORGETTING", voice="am_liam", music="sparkle", speed=1.04, part1=True,
  hook="At midnight on New Year's, everyone forgets one person.", hook_sub="IN THIS WORLD", banner_col=(255, 225, 120),
  end_q="Who would you write a note about?", end_sub="",
  scenes=[
   ("hook",      ["In this world, at midnight on New Year's Eve, everyone forgets one person."]),
   ("forget",    ["Nobody chooses who. You wake up on January first, and someone is just gone.", "Their photos are still there. Their name means nothing."]),
   ("notes",     ["So every year, we write notes to ourselves.", "Your best friend is Leo. You love him. Find him."]),
   ("mom",       ["This year, I wrote twenty notes about my mom, and taped them everywhere."]),
   ("fireworks", ["At midnight, the fireworks went off.", "I held my breath."]),
   ("morning",   ["In the morning, I read every note. I remembered Mom. I remembered everyone.", "It worked."]),
   ("kitchen",   ["Then I went downstairs. Mom was crying at the table,", "holding a note in her own handwriting. It said, you have a son. Please remember him."]),
   ("who",       ["She looked up at me and whispered, who are you?"]),
  ],
  sfx=[("bells", "hook", 0, 2.2), ("hiss", "hook", 0, 0.3), ("crack", "hook", 0, 2.5), ("ding", "forget", 0, 2.0),
       ("paper", "notes", 0, 0.4), ("paper", "notes", 1, 0.0), ("paper", "mom", 0, 0.8), ("paper", "mom", 0, 2.0),
       ("hiss", "fireworks", 0, 0.1), ("crack", "fireworks", 0, 0.6), ("crack", "fireworks", 0, 1.2), ("heartbeat", "fireworks", 1, 0.0),
       ("birds", "morning", 0, 0.0), ("ding", "morning", 1, 0.0), ("steps", "kitchen", 0, 0.0), ("paper", "kitchen", 1, 0.0),
       ("heartbeat", "who", 0, 0.0), ("sting", "who", 0, 1.6)],
 ),
})

STORIES2.update({
 "n8": dict(
  title="SOULMATE TIMER", voice="af_bella", music="romance", speed=1.04, part1=True,
  hook="Everyone has a timer counting down to their soulmate.", hook_sub="IN THIS WORLD", banner_col=(255, 170, 210),
  end_q="Would you want a soulmate timer?", end_sub="",
  scenes=[
   ("hook",  ["In this world, everyone has a timer on their wrist,", "counting down to the second you meet your soulmate."]),
   ("zero",  ["Mine hit zero today. In the middle of a math test."]),
   ("door",  ["I looked up. The only person walking in was the new transfer student."]),
   ("pale",  ["He looked at his wrist. Then at me. And went pale."]),
   ("wrist", ["Because his timer didn't say zero.", "It said, met. Three days ago."]),
   ("lunch", ["At lunch, he sat down across from me and showed me a photo on his phone."]),
   ("photo", ["A girl with my face. My eyes. My smile.", "He said, I met her three days ago. She told me she has a twin she's never met."]),
  ],
  sfx=[("tick", "hook", 0, 0.2), ("heartbeat", "hook", 1, 0.4), ("tick", "zero", 0, 0.2), ("ding", "zero", 0, 1.3), ("sting", "zero", 0, 1.4),
       ("creak", "door", 0, 0.5), ("steps", "door", 0, 1.6), ("heartbeat", "pale", 0, 0.8), ("sting", "pale", 0, 2.2),
       ("ding", "wrist", 1, 0.0), ("sting", "wrist", 1, 0.9), ("steps", "lunch", 0, 0.2), ("paper", "lunch", 0, 2.6),
       ("heartbeat", "photo", 0, 0.0), ("sting", "photo", 1, 3.2)],
 ),
})

STORIES2.update({
 "n2": dict(
  title="EVERY WORD COSTS A DAY", voice="af_nicole", music="hush", speed=1.02, part1=True,
  hook="Every word you say out loud takes one day off your life.", hook_sub="IN THIS TOWN", banner_col=(250, 225, 170),
  end_q="What would you say with one sentence?", end_sub="",
  scenes=[
   ("hook",    ["In this town, every word you say out loud takes one day off your life.", "So nobody talks."]),
   ("eyes",    ["We learned to speak with our eyes.", "Wide eyes means help. A slow blink means I love you. Looking away means goodbye."]),
   ("grandpa", ["My grandpa hasn't said a single word in sixty years.", "He's the oldest man in town."]),
   ("night",   ["Last night, he came into my room and looked at me with wide eyes.", "Help."]),
   ("talk",    ["Then he did something nobody here ever does. He talked.", "For an hour. Every story and every secret he had saved for sixty years."]),
   ("mayor",   ["At the end, he said one more sentence.", "Ask yourself why the mayor talks all day, and never gets any older."]),
   ("blink",   ["Then he blinked at me, slowly.", "And closed his eyes."]),
  ],
  sfx=[("ding", "hook", 0, 1.2), ("tick", "hook", 1, 0.0), ("paper", "eyes", 1, 0.0), ("ding", "eyes", 1, 1.4), ("ding", "eyes", 1, 3.2),
       ("creak", "grandpa", 0, 0.2), ("bells", "grandpa", 1, 0.3), ("creak", "night", 0, 0.6), ("heartbeat", "night", 1, 0.0),
       ("sting", "talk", 0, 2.2), ("paper", "talk", 1, 0.5), ("tick", "talk", 1, 1.5), ("bells", "mayor", 1, 0.2), ("sting", "mayor", 1, 2.6),
       ("heartbeat", "blink", 0, 0.3), ("hum", "blink", 1, 0.0)],
 ),
})

STORIES2.update({
 "p27": dict(
  title="THE PREDICTION WALL", voice="bm_fable", music="frost", speed=1.02, part1=True,
  hook="Every January 1st, your bedroom wall predicts your year.", hook_sub="IN MY TOWN", banner_col=(255, 215, 120),
  end_q="Would you open the door?", end_sub="",
  line_voice={"hello_0": ("af_sky", 1.12)},
  scenes=[
   ("hook",   ["In my town, on January first, everyone wakes up with one prediction for the new year, written on their bedroom wall.", "They always come true."]),
   ("dad",    ["Dad's said: You will finally fix the fence.", "He did."]),
   ("mom",    ["Mom's said: You will win a goldfish.", "She did."]),
   ("mine",   ["Mine were always boring.", "You will grow two centimeters.", "You will lose one sock."]),
   ("wall",   ["This morning, my wall said:", "Don't let your sister open the door on January third."]),
   ("sister", ["I don't have a sister."]),
   ("voice",  ["Then I heard a little voice from the room next to mine.", "The room that has always been empty."]),
   ("hello",  ["Good morning, big brother.", "Would you open the door?"]),
  ],
  sfx=[("bells", "hook", 0, 0.2), ("paper", "hook", 0, 1.0), ("ding", "hook", 1, 0.3),
       ("paper", "dad", 0, 0.2), ("knock", "dad", 1, 0.0), ("ding", "dad", 1, 0.4),
       ("paper", "mom", 0, 0.2), ("cheer", "mom", 1, 0.0), ("ding", "mom", 1, 0.4),
       ("tick", "mine", 1, 0.0), ("paper", "mine", 2, 0.0),
       ("birds", "wall", 0, 0.0), ("paper", "wall", 1, 0.0), ("sting", "wall", 1, 2.0), ("heartbeat", "sister", 0, 0.2),
       ("creak", "voice", 0, 0.8), ("hum", "voice", 1, 0.0), ("heartbeat", "hello", 0, 0.0), ("creak", "hello", 1, 0.3), ("sting", "hello", 1, 1.2)],
 ),
})
