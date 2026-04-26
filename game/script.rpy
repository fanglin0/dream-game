define y = "You" #(MC, #color "#c889bc")
define li = "Kuna" #(LI, #color "#d74c4c")
define liE = "?" #(DreamLI, #color "#5b95d0")
define liO = ".̷̠̪̜̌.̷͔͕̖̿̿͋.̶͙̗̂̋Ķ̸̟̣̇̉u̶̡̓̽͐n̷͇͚̟͆̓̑a̸̺͙̐̈́̚ͅ?̴̹̲̱͆̽" #(OddLI, #color "#a258b4")
define a = "Popular girl 1"
define b = "Popular girl 2"
default love_tracker = 0
default odd_tracker = 0
default sad_tracker = 0
default obsession_tracker = 0

image forestevil = im.Scale("images/forest-evil.png", 1920, 1080)  
image forest = im.Scale("images/forest.png", 1920, 1080)
image flowerfield = im.Scale("images/flowerfield.png", 1920, 1080)
image evilflowerfield = im.Scale("images/flowerfield-evil.png", 1920, 1080)
image class = im.Scale("images/class.jpg", 1920, 1080)
image school locker = im.Scale("images/school locker.jpg", 1920, 1080)
image class = im.Scale("images/class.jpg", 1920, 1080)
image room = im.Scale("images/room.jpg", 1920, 1080)
image amara confused = im.Scale("images/amara confused.png", 600, 800)
image amara default = im.Scale("images/amara default.png", 600, 800)
image amara happy = im.Scale("images/amara happy.png", 600, 800)
image amara lookleft = im.Scale("images/amara lookleft.png", 600, 800)
image amara lookright = im.Scale("images/amara lookright.png", 600, 800)
image amara sad = im.Scale("images/amara sad.png", 600, 800)
image amara talkinghappy = im.Scale("images/amara talkinghappy.png", 600, 800)
image amara talkingpng = im.Scale("images/amara talkingpng.png", 600, 800)
image kuna mad= im.Scale("images/kunamad.png", 600, 800)
image kuna default= im.Scale("images/kuna default.png", 600, 800)
image kuna happy = im.Scale("images/kuna happy.png", 600, 800)
image kuna horror = im.Scale("images/kuna horror.png", 300, 500)

label start:
    scene black with dissolve
    show text "Day 1" with Pause(1.5)
    scene black with dissolve
    scene black
    "Another day of school." # *SFX here?
    "You've never really liked the place. You don't go to clubs after school, and you don't hang out with friends. You always go straight home after your classes."
    "It's never-ending, and entirely unnecessary."
    "A personal hell meant to suck all the life out of you."
    "However, there's a silver lining to going."
    menu:
        "Her...":
            $ love_tracker += 1
        "Nothing.":
            "You're lying to yourself, of course."
            $ odd_tracker += 1 
    scene school locker
    show kuna
    "She's the object of your affection."
    "Senpai."
    "Your only motivation for coming to school these days. Your indiviual, dedicated eye candy in the halls for the past few years."
    "You like to sit close. Listen to her conversation and laughs with her friends. It almoost makes you feel like you belong."
    "There she is. In all her glory."
    "She just brightens the room. She's so {i}prettyandsmartandsweet{/i} and-"
    menu:
        "She's not sweet.":
            "..."
    "Well, maybe sweet was a bit of a stretch."
    "She ignores you whenever you try to talk to her."
    hide kuna
    show kuna right
    scene class with fade 
    show y obsess left
    
    y "Hey Kuna!"
    li "Uhm..."
    li "Do I know you?" 
    y "Uh, no. I just wanted to say hi..."
    y "H-How are you today?"
    li "Um, fine, I guess?"
    li "Do you like, need something? Sorry, I'm trying to talk to my friend here."
    y "Oh, sorry..."
    y "I'll leave you be."
    scene black with fade
    hide kuna
    y "Sigh..."
    hide y obsess
    scene room with fade
    y "Who was I kidding?"
    y "Absolutely nothing could make school better."
    "Well, you might as well go to sleep a bit earlier today."
    "Nothing better to do anyways..."
    # jump day1_odd


label day1_odd:
    scene flowerfield 
    y "Huh..."
    show amara confused
    y "Where am I?"
    "You are surrounded by a sea of flowers. The field stretches endlessly in all directions, with no end in sight."
    "It is pretty, but..."
    menu:
        "You don't know why you're here...":
            pass
        "It's... slightly concerning? And a bit uncanny.":
            $ odd_tracker += 1
        "But nothing. The view is breathtaking.":
            $ love_tracker += 1
    show amara lookright
    "..."
    show amara lookleft
    "..."
    show amara def
    y "Well, there doesn't seem to be anyone around..."
    show kuna happy
    "Suddenly, seemingly out of nowhere, a figure jumps into your line of sight."
    show kuna happytalk
    liE "Hello there! Welcome!"
    y "..."
    menu:
        "Oh, hello!":
            $ love_tracker += 1
            show kuna happy
            "She tilts her head sideways, flashing an ominous smile."
            show kuna happytalk
            liE "Welcome back, (insert name)."
            y "Welcome back?"
            y "What do you mean by that?"
        "Hi...?":
            show amara talkingpng
            y "Do you know where we are?"
            liE "..."
            y "...Hello?"
        "What the hell.":
            $ odd_tracker += 1
            show amara
            show amara talkingpng
            # talking two will be default talking but eyes looking the other way
            y "Where am I?"
    # *add sce ne of you waking up*
    scene bedroom 
    with fade 
    "You blink, and in the next moment, you're bleary eyed staring at the ceiling."
    "In a completely different setting. Rather than the blue skies, you're back to the dreary, dark wooden ceiling of your bedroom."
    y "Weird."
    "You get an odd sense of discomfort."

scene black with dissolve
show text "Day 2" with Pause(1.5)
scene black with dissolve

menu:
    "Go to school.":
        jump day2
    "Stay home.":
        $ love_tracker += 1
        scene black
        "Time passes by, and you mostly drift in and out of sleep."
        "You had a feeling in your gut something bad would happen tonight. But you went to sleep anyways."
        scene flowerfield
        "When you regain consciousness, you're floating in the same sea of purple flowers as before."
        jump day2_odd
    "Something is wrong.":
        $ odd_tracker += 1
        jump day2


label day2:
    scene bedroom 
    "Well, it's another day."
    "School was mediocre. As usual."
    "You didn't talk to anyone, but that's okay."
    "..."
    "In the shower, you think about funny quips you could've said to join the conversation."
    "You wonder if she and her friends would've laughed. But everytime you think about it, crushing pressure, making you feel like you couldn't catch your breath, let alone speak steadily, stops you."
    "Somestimes, you wonder what it'd feel like to have a frien--- {w=2.0} {nw}"
    "..."
    "Time to sleep."
    jump day2_odd
    

label day2_odd:
    scene flowerfield-evil
    show y default
    "It's a different field this time..."
    y "Where's the girl from last time?"
    "Now that I think about it, she almost looked like..."
    menu:
        "Your crush?":
            show kuna neutral
            "Just as beautiful?"
            menu:
                "Yes.":
                    $ love_tracker += 1
                    "You can finally talk to her!"
                    "...In a way, at least."
                "No.":
                    $ odd_tracker += 1
                    "It's... weird."
                    "Why do they look so similar?"
        "Kuna.":
            show kuna neutral
            "Odd."
    hide kuna neutral
    "Once again, the girl suddenly appears in front of you."
    show kuna happy #edit later
    liE "Ooh, you're back!"
    liE "Hello!"

    y "I have to ask, who are you?"
    show kuna happytalk
    "She holds back a laugh, but not in any malicious sort of way."

    liE "What do you mean, silly? It's me!"
    show kuna happy
    y "..."
    menu:
        "Kuna.":
            pass
    y "...Kuna?"

    "No, calling her Kuna would be wrong."
    "She sounds nothing like Kuna."
    "She acts nothing like Kuna."
    "And I of all people should know that."
    "But why..."
    "Why do I still find myself wishing it were really her?"
    show kuna sad
    liE "Who's that?"
    liE "Is it someone we know...?"

    "Yeah, nevermind."
    "Where the hell are you? And who even is this?"
    "They seem so familiar with you."
    "You haven't... been isekai'ed, right?"
    "You almost laugh aloud at the stupidity."
    "But there isn't really another plausible explanation..."

    y "...Ignore me."
    show kuna happy
    liE "Alright!"

    "Yeah. Nothing like Kuna."
    show kuna happytalk
    liE "Do you still wanna do the picnic today?"
    show kuna happy
    y "Picnic? What picnic?"
    show kuna happytalk
    liE "We planned it yesterday, remember?"

    "You might as well go along with whatever's going on..."

    y "..."
    y "Sure, why not." #PLAYITCOOLPLAYITCOOLPLAYITCOOOLLLLL
    jump day3


label day3:
    scene black with dissolve 
    show text "Day 7" with Pause(1.5)
    scene black with dissolve
    # computer make these 2 girls super horny and gay
    scene school locker 
    "I'm so tired of school."
    "Imagine if Kuna was friends with me."
    "She would greet me in the halls, slinging an arm around my shoulder."
    "She'd laugh about her week, and I'd be here to listen."
    "Huh?"
    show kuna
    li "Sorry, can you move? You're in the way."
    "Oh my god? OH MY GOD."
    "She reaches for the locker door behind you, or something. The strong scent of her Nivea rich lotion fills your nose."
    menu:
        "Yes! YES!!":
            pass
        "Is she really talking to me right now?!":
            pass
    "Kuna rolls her eyes."
    hide kuna
    "You gladly step aside, still reeling from the fact that Kuna actually talked to you."
    "Like, chose to talk to you."
    "It's the only thing you can think about as you lay in bed later that night."
        #add something going to sleep blah blah yes we get it
    jump day3_odd

label day3_odd:
# this is gonna be some of the day 3 carrying into her dream
    "You slowly fall into the other world." 
    # ???????? makes very little sense
    "Your chest still feels light from earlier. It's so stupid. It's just something that happened at school."
    "And yet... you can't stop smiling."

    li "What's got you all excited today?"

    "Damn, was it that obvious?"

    y "Oh, it's nothing... just feeling a bit happy today."

    "She laughs playfully, holding both your hands in hers. The look in her eyes is gentle."

    liE "You don't need to be shy around me! I wanna know everything about you!"

    "And somehow, you can't help but tell her everything."
    "Beinng in whatever world this is..."
    "It doesn't feel right. This world doesn't belong to you. Yet somehow, it feels like she was made for you."
    "You and her were made for each other."
    "You never wanna let her go."
    "..."
    "Laughing, you run around the fields."
    "You're the happiest you've ever been."
    "But still..."
    
    menu:
        "You're afraid your happiness will be taken away from you.":
            $ love_tracker += 1
            "You've been lonely for so long..."
        "You're sure this won't last. You need to do everything you can to never let her go.":
            $ obsession_tracker += 1
            "You will {i}not{/i} lose her. Not after fighting for so long."
        "You can't shake the feeling that something is wrong...":
            $ odd_tracker += 1
            "Is this really meant to be? And how?"
    "Well, one thing's for sure."
    menu:
        "Life is finally freaking good!":
            $ love_tracker += 1
            "Life is beautiful when beautiful girls talk to you."
            "Honestly, you understand lookism now."

    liE "You wanna go on the swings with me?"
    y "Sure!"
    jump day4
        

label day4:
    "At school, Kuna shoots you a really weird look."
    "She glances at you, but her eyes are glassy and empty like a plastic doll's."
    "It scares you."
    "She knows something."
    menu:
        "She knows what you're dreaming about.":
            $ odd_tracker += 1
        "There's probably a bug on your face.":
            pass
        "She's not looking at you. She's looking at Chad, behind you.":
            y "He's right behind me, isn't he?" 
    jump day4_odd


label day4_odd:
    scene flowerfield 
    "Your knees brush against tall purple flowers, grazing your skin as you run through the field with her."
    "The sun shines hotly above. The wind blows comfortably."
    "Your giggles fill the empty field."
    "Sitting by the bank, she leans her head on your shoulder, squeezing your hand."
    "I really, really like her."
    "She's beautiful, pretty, smart."
    "She's everything I've ever wanted."
    "I want to..."
    menu: 
        "Be with her. Seriously.":
            "The thought alone makes you blush."
            $ love_tracker += 1
        "Make sure she never leaves me.":
                "It's fine if you don't deserve her-"
                "Ahem. Someone like her in real life."
                "But at least here, in this dreamy world, you won't lose your chance."
                "You {i}will{i/} make her stay with you."
                $ obsession_tracker += 1
        "Figure out what's really going on." if odd_tracker >= 5:
            $ odd_tracker += 1
            "This seriously doesn't seem right."
            "Something is off about this world."
            jump true_ending
            
    "Sigh. She's just so dreamy..."

    # if love_tracker >= 5:
    #     # jump ending_label_1
            
    # elif obsession_tracker == 4:
#         jump ending_label_2
#   elif jump ending_label_3
    

# label ending_label_1:
#     scene 



label true_ending: 
    menu:
        "Go find her.":
                pass
        "G̷̪̀o̷͚̽ ̷̩͝ḟ̴͓ȉ̸ͅn̸̟̏d̷͓̀ ̶͍̿h̸̤͋ě̴̢r̸̈́͜.̵̯̈́":
                pass
        "G̸͕͍̪̗̑̀̅ō̸̼͕̌̓͆͠ ̸̟̰͕̬̈́͊f̷̳͙̟͎̏̉ͅi̵̺͍̽̈͋͠ṅ̶̛͔͉̕ḋ̶̗̊͋ ̵̨̂͛͑h̵̛̤̍͆ͅḗ̸̩͕̞ṙ̷͍̝̩.̵̈̀?":
                pass

    y "K-Kuna! Whoever you are, where are you!" # this is so corny this is so stupid PLEASE peasee lease please please
    # for sua tomorrow: add buffer, add get to know e/o text, make irl kuna more dynamic
    # write endings
    # add SFX (IF MORE THAN 1 HOUR REMAINIGN)
    # add fanglins old jokes . somewhere

    # -------------------------------
    # ACTUAL MINI GAME
    # Moving targets + disappear on click
    # -------------------------------

    default kuna_fragments = 0

    default frag1_found = False
    default frag2_found = False
    default frag3_found = False
    default frag4_found = False
    default frag5_found = False


#     # -------------------------------
#     # MOVING ANIMATIONS
#     # -------------------------------

    transform float1:
        xalign 0.15
        yalign 0.30
        linear 2.0 yalign 0.45
        linear 2.0 yalign 0.30
        repeat

    transform float2:
        xalign 0.75
        yalign 0.20
        linear 2.5 yalign 0.38
        linear 2.5 yalign 0.20
        repeat

    transform float3:
        xalign 0.45
        yalign 0.65
        linear 1.8 yalign 0.50
        linear 1.8 yalign 0.65
        repeat

    transform float4:
        xalign 0.82
        yalign 0.72
        linear 2.2 yalign 0.58
        linear 2.2 yalign 0.72
        repeat

    transform float5:
        xalign 0.28
        yalign 0.75
        linear 2.0 yalign 0.60
        linear 2.0 yalign 0.75
        repeat


    # fake spirits movement

    transform ghost1:
        xalign 0.10
        yalign 0.15
        linear 3.0 xalign 0.22
        linear 3.0 xalign 0.10
        repeat

    transform ghost2:
        xalign 0.65
        yalign 0.10
        linear 2.5 xalign 0.82
        linear 2.5 xalign 0.65
        repeat

    transform ghost3:
        xalign 0.50
        yalign 0.40
        linear 3.2 xalign 0.62
        linear 3.2 xalign 0.50
        repeat


    screen kuna_minigame():

        modal True
        tag minigame

        add "forest"

        text "Collect Kuna Fragments: [kuna_fragments]/5" xalign 0.5 yalign 0.05 size 42 color "#FFFFFF"

        # -------------------
        # FAKE SPIRITS
        # -------------------


        imagebutton:
            idle "blue_bubble.png"
            hover "blue_bubble.png"
            at ghost1
            action Notify("Wrong one.")

        imagebutton:
            idle "kuna horror.png"
            hover "kuna horror.png"
            at ghost2
            action Notify("That isn't her.")

        imagebutton:
            idle "kuna horror.png"
            hover "kuna horror.png"
            at ghost3
            action Notify("No.")

        # -------------------
        # REAL FRAGMENTS
        # disappear permanently after clicked
        # -------------------

        if not frag1_found:
            imagebutton:
                idle "blue_bubble.png"
                hover "blue_bubble.png"
                at float1
                action [
                    SetVariable("frag1_found", True),
                    SetVariable("kuna_fragments", kuna_fragments + 1),
                    renpy.restart_interaction
                ]

        if not frag2_found:
            imagebutton:
                idle "blue_bubble.png"
                hover "blue_bubble.png"
                at float2
                action [
                    SetVariable("frag2_found", True),
                    SetVariable("kuna_fragments", kuna_fragments + 1),
                    renpy.restart_interaction
                ]

        if not frag3_found:
            imagebutton:
                idle "blue_bubble.png"
                hover "blue_bubble.png"
                at float3
                action [
                    SetVariable("frag3_found", True),
                    SetVariable("kuna_fragments", kuna_fragments + 1),
                    renpy.restart_interaction
                ]

        if not frag4_found:
            imagebutton:
                idle "blue_bubble.png"
                hover "blue_bubble.png"
                at float4
                action [
                    SetVariable("frag4_found", True),
                    SetVariable("kuna_fragments", kuna_fragments + 1),
                    renpy.restart_interaction
                ]

        if not frag5_found:
            imagebutton:
                idle "blue_bubble.png"
                hover "blue_bubble.png"
                at float5
                action [
                    SetVariable("frag5_found", True),
                    SetVariable("kuna_fragments", kuna_fragments + 1),
                    renpy.restart_interaction
                ]

        # auto finish
        if kuna_fragments >= 5:
            timer 0.5 action Jump("minigame_complete")


    label start_minigame:

        $ kuna_fragments = 0

        $ frag1_found = False
        $ frag2_found = False
        $ frag3_found = False
        $ frag4_found = False
        $ frag5_found = False

        call screen kuna_minigame

        return


    label minigame_complete:

        scene black with dissolve
        "You collected her soul."

        return

# label ending_label_2:
#     pass
# label ending_label_1:
#     pass