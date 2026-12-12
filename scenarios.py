from player_stats import update_stats
from debuff import debuff
from distance_remain import distance_remaining

CORE_STATS = ("health", "hunger", "thirst")
TARGET_DISTANCE = 10
WIN_STAT_MINIMUM = 50

def check_loss(player_stats):
    """ If one of the player stats reach 0, the game ends with a messge
   
    Args:
        player_stats(dict): The players current stats
        
    Returns:
        bool: True if a stat reaches 0, False otherwise
        
    Side effects:
        Ends game and prints message 
    """
    for stat in CORE_STATS:
        if player_stats[stat] <= 0:
            print(f"\n[GAME OVER]\n You were lost in Yttrailium... \nYour {stat} hit 0.")
            return True
    return False


def progression(scenario, player_stats):
    """ Scenarios will occur every turn until reaching 10 total scenarios
    
    Args:
        scenario (str): Gives the player the scenarios title and choices
        player_stats(dict): The players current stats
    
    Returns:
        dict[str, int]: Updates stats after choice outcome
    
    Side effects:
        Asks for user input, returns scenario outcome, and changes player stats
    """
    print(f"\n[EVENT] {scenario['title']}\n{scenario['text']}\n")
    
    choices = list(scenario["choices"])
    for i, c in enumerate(choices, 1):
        print(f"({i}) {c['prompt']}")
    
    while True:
        choice = input("\n[CHOICE]\n Select 1-3: ").strip()
        if choice in ("1", "2", "3", ):
            break
        print("Select 1, 2, or 3.")
            
    player_choice = choices[int(choice) - 1]
    print(f"\n[OUTCOME]\n {player_choice['outcome']}")
    
    # Stat changes to player
    changes = player_choice.get("stats", {})
    player_stats = update_stats (player_stats, changes)
    for stat, change in changes.items():
        print(f"({change:+d} {stat.capitalize()})")
    
    # Days traveled (Turn counter)
    traveled = player_choice.get("distance", 0)
    player_stats["travel_log"].append(traveled)
    print(f"+{traveled} days traveled")
    
    # Gained item
    if "items" in player_choice:
        player_stats["items"].append(player_choice["items"])
        print(f"Gained {player_choice['items']}")
    
    # Condtion affliction
    if "condition" in player_choice:
        player_stats["condition"] = player_choice["condition"]
        player_stats["untreated_turns"] = 0
        print(f"(Inflicted with: {player_choice['condition']})")
    
    # Debuff (Automatically used 'remedys' when held/gained)
    if player_stats["condition"] and all(player_stats[s] > 0 for s in CORE_STATS):
        player_stats["untreated_turns"] += 1
        used_remedy = "remedy" in player_stats["items"]
        
        debuff_result = debuff(
            player_stats["condition"],
            player_stats,
            player_stats["untreated_turns"],
            used_remedy=used_remedy,
        )
        
        # Damages players stats
        penalties = {
            "health": -debuff_result["health_debuff"],
            "hunger": -debuff_result["hunger"],
            "thirst": -debuff_result["thirst"]
        }
        
        player_stats = update_stats(player_stats, penalties)
        
        if used_remedy:
            player_stats["items"].remove("remedy")
            player_stats["condition"] = None
            player_stats["untreated_turns"] = 0
            print("(The remedy you had was used up!)")
        
    return player_stats
    
    
    # 1. Event
def main():
    
    player_stats = {
        "health": 50, 
        "hunger": 50, 
        "thirst": 50, 
        "items": [],
        "condition": None,
        "untreated_turns": 0,
        "travel_log": [],
        }
    

    
    scenarios = [
        {
            # Day 1
            "title": ("\n[Choosing a path]"),
            
            "text": 
        ("After a rough night, you wake up in an uncanny place."
        "\nThe fog clears as you explore, revealing three different paths.\nWhich do you take?"),
            
            "choices": [
                # Good choice
                {"prompt": "The brushline where you see something rustle in grass.",
                "outcome": "Stepping into the brush, a rabbit runs off. You find the hikers bag it was chewing on",
                "stats": {"hunger": 10},
                "items": "remedy"},
                
                # Neutral choice
                {"prompt": "The treeline that still holds the morning fog.",
                "outcome": "Passing into the treeline, the fog adds to your paranoia. It takes you longer to get out of the woods.",
                "stats": {"health": -5},
                "distance": 1},
                
                # Bad Choice
                {"prompt": "The hiking trail where no bugs or birds call.",
                "outcome": "The animals were silent for a reason. You feel the eyes of something large watching you. Hearing heavy footsteps behind you, you scramble up the path.",
                "stats": {"health": -10, "thirst": -5},   
                "distance": 1,
                "condition": "exhaution"},
            ],
        },
        {
            # Day 2
            "title": ("\n[Solid Snake]"),
                    
            "text": 
            ("Trying to remember where you were last night leaves you careless."
            "\nYou hear a snake hissing from its clutch of eggs in front of you.\nThe only way is forward. What do you do?"),
                    
            "choices": [
             # Good choice
             {"prompt": "Slowly move around it.",
            "outcome": "The snake eyes you warily, letting you pass as it defends its eggs. The way ahead is clear",
            "stats": {"health": 10},
            "distance": 1},
                        
             # Neutral choice
            {"prompt": "Toss a rock at it.",
            "outcome": "he pebble you threw bounces off its head. The snake hisses and lunges at you from atop its clutch. You take the long way around, thinking of scrambled eggs.",
            "stats": {"hunger": -5},
            "distance": 1},
                        
            # Bad Choice
            {"prompt": "Run past it.",
            "outcome": "You trip over your untied laces in a hurry, faceplanting next to it. The snake bites you on the nose before you scream and run off",
            "stats": {"health": -10, "thirst": -5},   
            "distance": 1,
            "condition": "illness"},
            ],
        },
    ]
    
    for s in scenarios:
        player_stats = progression(s, player_stats)
        remaining = distance_remaining(player_stats["travel_log"], TARGET_DISTANCE)
        
        print(
            f"Stats = Health {player_stats['health']}, "
            f"Hunger = {player_stats['hunger']}, Thirst: {player_stats['thirst']}, "
            f"Distance Remaining: {remaining} days"
        )
        
        if check_loss(player_stats):
            return
        if remaining == 0:
            if all(player_stats[stat] >= WIN_STAT_MINIMUM for stat in CORE_STATS):
             print("\nYou survived Yttrailum! You made it out alive!")
            else:
                low_stats = [
                    f"{stat} ({player_stats[stat]}/{WIN_STAT_MINIMUM})"
                    for stat in CORE_STATS
                    if player_stats[stat] < WIN_STAT_MINIMUM
                ]
                print(
                    "\n[GAME OVER]\n You weren't strong enough to escape Yttralium...\n"
                    f"Stats needed: {WIN_STAT_MINIMUM}, \nStats Held: {low_stats}"
                )
            
            return

if __name__ == "__main__":
    main()