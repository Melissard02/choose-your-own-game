import pygame
import sys


#Run Pygame
pygame.init()

#Window Size
screen = pygame.display.set_mode((800,600))
pygame.display.set_caption("Choose Your Own Adventure")


#Initial Game variable
font = pygame.font.Font(None, 30)

#Set Colors
colors = {
    "WHITE" : (255, 255, 255),
    "BLACK" : (0,0,0),
    "RED" : (255, 0, 0),
    "GREEN" : (0,255,0),
    "BLUE" : (0, 0, 255),
    "YELLOW" : (255, 255, 0),
    "PURPLE" :  (128, 0, 128),
    "ORANGE" : (255, 165, 0),
    "PARCHMENT" : (251,243,234),
    "BROWN" : (82, 51, 16)
}

#Automatically wrap long text
def wrap_text(text, font, max_width):
    words = text.split(' ')
    lines = []
    current_line = ""

    for word in words:
        test_line = f"{current_line} {word}".strip()
        if font.size(test_line)[0] <= max_width:
            current_line = test_line
        else:
            lines.append(current_line)
            current_line = word
    lines.append(current_line)
    return lines

#Display all text on the screen
def display_text(text, x, y, color=colors["BLACK"], max_width=700, padding=10):
    #Wrap text to fit width
    lines = wrap_text(text, font, max_width)

    

    # Render each line of text with padding
    for i, line in enumerate(lines):
        text_surface = font.render(line, True, color)
        screen.blit(text_surface, (x + padding, y + padding + i * font.get_linesize()))
    
    
    
    
    #for i, line in enumerate(lines):
        #Render the Text
     #   text_surface = font.render(line, True, color)
        #Blit the text onto the sceen at (x,y)
      #  screen.blit(text_surface, (x, y + i * 30)) #25 pixels vertical spacing

#Get the players name
def get_user_name():
    #Get the user's name
    name = "Adventurer"
    input_active = True

    while input_active:
        screen.fill(colors["WHITE"])

        # Display input prompt
        display_text("Welcome Adventurer! What is your name?", 50, 100)
        display_text(name, 50, 150)
        display_text("Press Enter to confirm, or Backspace to change the name.", 50, 200)
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            #Triggers if the users presses a key on the keyboard
            if event.type == pygame.KEYDOWN:
                #User Presses the Enter/Return key
                if event.key == pygame.K_RETURN:
                    input_active = False
                #User Presses the Backspace Key
                elif event.key == pygame.K_BACKSPACE:
                    name = name[:-1]
                else:
                #User presses a letter or number key
                    name += event.unicode
    return name


#Story structure with placeholder player name
def get_story(name):
    return {
    "start": {
        "Text": f"""Welcome, {name}! My name is Whiskers, I'm Mayor of Flurrybottom, where the scones are flaky, 
        and, oh yes, we have a *small* dragon problem. No biggie, just your average 
        fire-breathing menace! Care to lend a paw—or hand?""",
        "choices": {
            "question": "I'm sorry did you say dragon?",
            "act": "Right, trouble. Point me in the right direction and I'll deal with it!"
        }
    },

    "question": {
        "Text": f"""The problem, my dear adventurer, is that there's a dragon lurking near town. 
        So far, it's been quieter than a library full of sleeping cats, but who knows how long that'll last?""",
        "choices": {
            "inquisitive": "Has anyone tried, you know, *talking* to it?",
            "careful": "Of course, better safe then burned. What's the plan?"
        }
    },

    "act": {
        "Text": f"""Whoa there, {name}! It's not as simple as waving a stick and saying "Shoo, dragon!" 
        We need smarts, not just muscles, to deal with this beast.""",
        "choices": {
            "direct": "My muscles got brains. Just watch. (Leave)",
            "careful": "What do you suggest?"
        }
    },

    "inquisitive": {
        "Text": f"""Talk to a dragon! Well...that's impossible! Ha! Ha! Though I suppose no one has tried...""",
        "choices": {
            "talk": "I'm giving it a shot, maybe it's friendly. (Leave)",
            "careful": "If we can't talk to it, what should we do instead?"
        }
    },

    "careful": {
        "Text": """We send in a battalion of our bravest soldiers! And, of course, 
        *you*—with this dazzling staff! (Mayor Whiskers dramatically 
        unveils a sparkly staff that glows like a disco ball.)""",
        "choices": {
            "staff": "Oooh! Shiny!!",
            "direct": "Soldiers, schmoldiers. I'll do this my way. (Leave)"
        }
    },

    "staff": {
        "Text": f"""This, {name}, my friend, is the Great Staff of Somnia! A wizard's answer to a good nap. 
        Wave it, and that dragon will be snoozing deeper than a kitten after dinner!""",
        "choices": {
            "take": "Awesome! I'll take it! (Leave.)",
            "direct": "Magic's not my style. I'll stick to old-school heroics. (Leave)"
        }
    },

    "direct": {
        "Text": """You leave Mayor Whiskers' office, determination in your step. 
        The dragon looms on a nearby mountain like a big, scaly cloud of trouble. 
        When you reach its lair, you find it snoozing on a treasure hoard that 
        sparkles.""",
        "choices": {
            "attack": "Punch the dragon (Yes, really)",
            "steal": "Pocket some gold and run."
        }
    },

    "talk": {
        "Text": """You scale the mountain, heart pounding like a drum solo. 
        When you reach the top, you see the dragon sleeping on a pile of gold and gems. 
        The dragon's red scales shimmer as it snoozes atop its treasure.""",
        "choices": {
            "wake": "Tap the dragon on the nose.",
            "run": "This was a horrible idea! Run away!"
        }
    },

    "take": {
        "Text": """Staff in hand, you lead a troop of soldiers up the mountain. 
        Their armor clinks noisily—so much for stealth. 
        The dragon softly slumbers in its nest.""",
        "choices": {
            "use": "Use the Staff of Somnia!",
            "soldiers": "Let the soldiers attack!"
        }
    },

    "attack": {
        "Text": """You punch the dragon square on the nose. Turns out, punching a dragon feels like punching a boulder. 
        The dragon's heavy eyelids open and look at you. It blows smoke out of its nostrils. Uh-oh.""",
        "choices": {
            "dodge": "Dodge the fireball heading your way!",
            "apologize": "Beg like your life depends on it (it does)."
        }
    },

    "steal": {
        "Text": """You decide to quietly steal a handful of gold and sneak back down the mountain. 
        You decide to pull off a sneaky heist, grabbing a fistful of shiny gold. You skip down the mountain, 
        content in victory. Then a loud ROAR shakes the earth. Uh-oh. The dragon's awake, and it's clearly not happy!""",
        "choices": {
            "run": "Run faster down the mountain.",
            "hide": "Try to hide among the rocks."
        }
    },

    "wake": {
        "Text": """The dragon's eyes open slowly, and it stares at you, unimpressed. 
        After a moment, it speaks, 'Who are you, little human, and why have you disturbed my sleep?'""",
        "choices": {
            "introduce": f"My name is {name} and I was sent by Mayor Whiskers and the town Flurrybottom.",
            "run": "Actually this was a mistake I'll be leaving now. (Run)"
        }
    },

    "run": {
        "Text": """With adrenaline fueling your legs, you sprint down the mountain like your pants are on fire (thankfully, they're not... yet). 
        You glance back and spot the dragon watching you from the peak, glaring but not pursuing. Seems like it's more annoyed than hungry.""",
        "choices": {
            "report": "Go back to town and report to the Mayor.",
            "abandon": "Decide you've had enough of small-town drama and set out on a grand new adventure!"
        }
    },

    "use": {
        "Text": """You whip out the Staff of Somnia like a wizard on a mission, pointing it at the dragon. 
        The staff glows a dreamy purple, and the dragon starts to yawn. 
        Before you know it, it's snoozing peacefully.""",
        "choices": {
            "leave_w_soliders": "Quietly sneak away with the soldiers.",
            "reward": "Treat yourself to a small nugget of treasure. Surely the dragon won't mind... right?"
        }
    },

    "soldiers": {
        "Text": """With a mighty cry of “CHARGE!” you send the soldiers into battle. They surround 
        the dragon and unleash their best attacks, but the beast wakes up mid-snore. It's cranky, 
        fire-breathing, and not in the mood for nonsense. After a fiery display, the soldiers retreat, 
        leaving you wondering if this might've been a teensy bit of a bad idea.""",
        "choices": {
            "use": "Give the Staff of Somnia a whirl.",
            "report": "Fall back to town and come up with Plan B (or C, or D...)"
        }
    },

    "dodge": {
        "Text": """You manage to dodge the dragon's fiery breath, but it continues to chase you. 
        You run down the mountain with the dragon hot on your heels.""",
        "choices": {
            "hide": "Try to find a hiding spot.",
            "apologize": "Try apologizing to calm it down."
        }
    },

    "apologize": {
        "Text": """You apologize profusely to the dragon, explaining that you didn't mean to anger it. 
        The dragon pauses, seeming to consider your words.""",
        "choices": {
            "explain": "Explain your mission from the Mayor.",
            "offer_gold": "Offer to return the stolen gold."
        }
    },

    "hide": {
        "Text": """You find a hollow spot among some rocks. You hear the dragon roaring above you. It is
        very upset, and a little sad. Eventually it seems like the dragon has left.""",
        "choices": {
            "report": "Make a run for town and report to Mayor Whiskers.",
            "stay": "Stay in your spot."
        }
    },

    "introduce": {
        "Text": f"""It is good to meet you {name}. It has been a long time since anyone came to visit me.
        Who is Mayor Whiskers, and what can I do for you?""",
        "choices": {
            "explain": "Explain your mission from the Mayor.",
            "friend": "You are a very beautiful dragon, I came to talk with you. Maybe we can be friends?"
        }
    },

    "report": {
        "Text": f"""You make it to Mayor Whiskers office. '{name}! What happened?'""",
        "choices": {
            "truth": "The dragon is awake, but it didn't follow us back here. We need a new plan.",
            "lie": "(Lie) We took care of the dragon, it won't bother us anymore!"
        }
    },

    "abandon": {
        "Text": """You run away from dragon as fast as your legs can carry you. No one follows you.
        You are too scared to show your face. And so you wander the world alone for the rest of your days.""",
        "choices": {
            "ending_1": "THE END."
        }
    },

    "leave_w_soliders": {
        "Text": f"""You return back to Mayor Whisker's office. {name}! What happened is the dragon dealt with?""",
        "choices": {
            "ending_2": "The dragon has fallen into a deeper sleep. The town will be safe!"
        }
    },

    "reward": {
        "Text": """With a pocketful of gold, you set off to start your own kingdom. 
        Turns out, ruling is just as tricky as dragon-slaying, but at least it comes with a throne!""",
        "choices": {
            "ending_1": "THE END"
        }
    },

    "explain": {
        "Text": """Well little human, I certainly didn't mean to frighten any of the small ones in the village. 
        I am just here trying to sleep.""",
        "choices": {
            "peace_treaty": "If you promise not hurt any of the villagers, I can convince the Mayor to make peace with you.",
            "compromise": "That may be true but still they are scared of you. Perhaps you can choose a different mountain to live in?"
        }
    },

    "offer_gold": {
        "Text": """Little human, if you return everything you have stolen from me, I will allow you to live. 
        But you must then leave me to sleep in peace.""",
        "choices": {
            "report": "Return the gold and return to Mayor Whiskers.",
            "abandon": "Run away while the dragon is distracted."
        }
    },

    "stay": {
        "Text": f"""Eventually you hear the dragon leave. This might be your chance.""",
        "choices": {
            "abandon": "Run away while the dragon is gone.",
            "report": "Report back to Mayor Whisker's office."
        }
    },

    "friend": {
        "Text": f"""The dragon chuckles, a sound like distant thunder. 'You flatter me little human. 
        It's been centuries since anyone offered me friendship. Very well, I accept.'""",
        "choices": {
            "peace_treaty": "Now that we are friends, would you agree to make peace with the town?",
            "leave_together": "Let's ditch this mountain and have an adventure! What do you say?"
        }
    },

    "truth": {
        "Text": f"""Oh no! Thank you for telling me the truth {name}. We will make sure that this is dealt with in the future.""",
        "choices": {
            "future": "You can count on me!",
            "ending_3": "Don't ask me next time. That dragon and me are on seperate terms now."
        }
    },

    "lie": {
        "Text": f"""Thank you {name}! I knew I could count on you!""",
        "choices": {
            "ending_4": "Of course.....you're welcome.",
        }
    },

    "peace_treaty": {
        "Text": f"""Very well, my little human. I will not harm any of the tiny villagers. You have my word. Now go
        inform this Mayor Whiskers.""",
        "choices": {
            "ending_5": "Tell the Mayor the good news!"
        }
    },

    "compromise": {
        "Text": f"""It is hard to be a dragon. Everyone fears you, even when you don't want to hurt anyone. I will leave, but tell this
        Mayor that we could have been allies.""",
        "choices": {
            "ending_6": "Tell Mayor Whiskers the dragon's message."
        }
    },

    "leave_together": {
        "Text": f"""The dragon roars with laughter, then lowers a wing. 'Climb aboard, little friend!' 
        Moments later, you're soaring through the clouds, laughing into the wind.
        Together, you dodge storms, visit hidden lands, and sing ballads about how dragons and humans can be friends. 
        Your stories become legend.""",
        "choices": {
            "ending_1": "THE END"
        }
    },

    "future": {
        "Text": f"""A few days later the Mayor calls you back into his office, '{name}, I'm glad you're back. We have a new plan.
        This here is the Staff of Somnia. You and a battelion of my best soliders are going to use to put the dragon into a deep deep sleep.'""",
        "choices": {
            "take_future": "Alright, but this is the last time I go back. (Take the Stafff)",
            "ending_3": "No, this is a death wish. I'm done. (Leave)"
        }
    },

    "take_future": {
        "Text": f"""You take the staff and leave the Mayor's office. Soldiers follow behind you.
        They are ready to protect you should the dragon attack. You return to the dragon's home. 
        The dragon is there, laying in her nest with one eye open.""",
        "choices": {
            "use": "Use the staff of Somnia",
            "apologize_future": "Try talking to the dragon."
        }
    },

    "apologize_future": {
        "Text": f"""You apologize profusely to the dragon, explaining that you didn't mean to anger it. 
        The dragon pauses, seeming to consider your words. 'Speak but do not anger me further, or I will eat you.""",
        "choices": {
            "explain": "Explain your mission from the Mayor."
        }
    },

    "ending_1": {
        "Text": f"""Thank you for playing! Mayor Whiskers has added you, {name}, to the Flurrybottom Hall of Fame (right next to Sir Pounce-a-Lot). 
        If you didn't enjoy it, blame the dragon—they proofread the script!""",
        "choices": {
            "start": "Play Again?",
            "quit": "Quit"
        }
    },

    "ending_2": {
        "Text": f"""The town throws a grand feast in your honor, complete with dragon-shaped pastries and a fire-breathing contest 
        (thankfully, the dragon doesn't attend). {name}, you're now the official Flurrybottom Hero—business cards pending!""",
        "choices": {
            "ending_1": "THE END"
        }
    },

    "ending_3": {
        "Text": f"""The dragon peacefully coexists with Flurrybottom, occasionally swooping down to borrow sugar or attend karaoke night.
        You? {name}, you're still a hero, even if your story ends with a shrug and a solid 'no' to adventure.""",
        "choices": {
            "ending_1": "THE END"
        }
    },

    "ending_4": {
        "Text": f"""You feel a quick pang of guilt, but quickly distract yourself with a celebratory pie (dragons and diplomacy are hard work).
         The dragon, meanwhile, is still snoozing atop its mountain, dreaming of gold-flavored cupcakes..""",
        "choices": {
            "ending_1": "THE END"
        }
    },

    "ending_5": {
        "Text": f"""Mayor Whiskers throws a town-wide bash for the dragon. The villagers grow fond of the big scaly snoozer,
         and someone even knits it a gigantic scarf. Flurrybottom becomes famous for its dragon-friendly hospitality!""",
        "choices": {
            "ending_1": "THE END"
        }
    },

    "ending_6": {
        "Text": f"""Mayor Whiskers sighs but decides to rename the mountain {name}-top, in your honor anyway. 
        As for the dragon, it sends a thank-you note for the suggestion, apparently it is now living on a sunny beach.""",
        "choices": {
            "ending_1": "THE END"
        }
    }
}
#"xxx": {
    #    "Text": f"""text text text text""",
    #    "choices": {
    #        "xxx": "text text text",
    #        "xxx": "text text"
    #    }
    #},

#Run the Title Screen
def title_screen():
    title_displayed = True
    while title_displayed:
        #Background Fill
        screen.fill(colors["WHITE"])

        #Title Screen Text
        title_text = ("Choose your own Adventure")
        text_surface = font.render(title_text, True, colors["BLACK"])
        text_width = text_surface.get_width()
        screen.blit(text_surface, ((800 - text_width) // 2, 100))
        
        #Instructions to continue
        display_text("Press any key to start", 270, 400)

        #Continuely Update Display Screen
        pygame.display.flip()

        #Check for key press to exit title screen
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                title_displayed = False
        
        
#Display story nodes and options
def display_story_node(node):
    #Clear the screen
    screen.fill(colors["WHITE"])

    #Display main text
    display_text(node["Text"], 50, 50, padding=20)

    #Display each choice option
    y_offset = 300
    for i, choice_text in enumerate(node["choices"].values(), start=1):
        display_text(f"{i}. {choice_text}", 70, y_offset, padding=10)
        #y_offset += 70
        y_offset += font.get_linesize() + 20

    pygame.display.flip()
    
# Main game function
def main():
    title_screen()
    name = get_user_name()
    story = get_story(name)

    #start at the first story node
    current_node = "start"

    running = True
    while running:
        # Get the current story node and display it
        node = story[current_node]
        display_story_node(node)
        
        # Wait for the player to choose an option
        choice_made = False
        while not choice_made:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                    choice_made = True
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_1:
                        # First choice
                        choice_key = list(node["choices"].keys())[0]
                        if choice_key == "quit":
                            running = False
                            choice_made = True
                        else:
                            current_node = choice_key
                            choice_made = True
                    elif event.key == pygame.K_2 and len(node["choices"]) > 1:
                        # Second choice
                        choice_key = list(node["choices"].keys())[1]
                        if choice_key == "quit":
                            running = False
                            choice_made = True
                        else:
                            current_node = choice_key
                            choice_made = True
        
        # End game if there are no more choices in the current node
        if not running:
            break
        if not story[current_node]["choices"]:
            display_text("The End", 350, 500, colors["RED"])
            pygame.display.flip()
            pygame.time.delay(2000)
            running = False

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()