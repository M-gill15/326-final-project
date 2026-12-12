from player_stats import update_stats
from debuff import debuff
from distance_remain import distance_remaining

CORE_STATS = ("energy", "hunger", "thirst")
TARGET_DISTANCE = 10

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
    print(f"\n[EVENT] {scenario['title]']}\n{scenario['text']}\n")
    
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
    for stat, change in changes.item():
        print(f"({change:+d} {stat.capitalize()})")
    
    # Days traveled (Turn counter)
    traveled = player_choice.get("distance", 0)
    player_stats["travel_log"].append(traveled)
    print(f"+{traveled} days traveled")
    
    # Gained item
    if "item" in player_choice:
        player_stats["items"].append(player_choice["item"])
        print(f"Gained {player_choice['item']}")
    
    
    
    return player_stats
    
    
    # 1. Event
def main():
    
    player_stats = {"energy": 50, "hunger": 50, "thirst": 50, "items": []}
    
    scenarios = [
        {
            "title": ("[Choosing a path]"),
            
            "text": 
        ("After a rough night, you wake up in an uncanny place."
        "The fog clears as you explore, revealing three different paths. \n Which do you take?"),
            
            "choices": [
                # Good choice
                {"prompt": "The brushline where you see something rustle in grass.",
                "outcome": "Stepping into the brush, a rabbit runs off. You find the hikers bag it was chewing on",
                "stats": {"hunger": 10},
                "item": "remedy"},
                
                # Neutral choice
                {"prompt": "The treeline that still holds the morning fog.",
                "outcome": "Passing into the treeline, the fog adds to your paranoia. It takes you longer to get out of the woods.",
                "stats": {"energy": -5}},
                
                # Bad Choice
                {"prompt": "The hiking trail where no bugs or birds call.",
                "outcome": "The animals were silent for a reason. You feel the eyes of something large watching you. Hearing heavy footsteps behind you, you scramble up the path.",
                "stats": {"energy": 10, "water": -5}},   
            ],
        },
    ]

if __name__ == "__main__":
    main()