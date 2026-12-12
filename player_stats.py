def update_stats(stats, changes):
    """Keeps track of player stats and updates player stats after a choice is made in story.
    Args:
        stats (dict[str, int]): stat name and current value.
        changes (dict[str, int]): stat names and amounts to add or subtract.
    Returns:
        dict[str, int]: updated stats.
    Side Effects:
        Changes the stat dictionary.
    """
    for stat, amount in changes.items():
        value = stats[stat] + amount
        
        if value < 0:
            value = 0
        elif value > 100:
            value = 100
            
        stats[stat] = value
    
    return stats


def find_survival_route(stats, scenarios):
    """Find a route that keeps the player alive.

    Pick the route with the strongest lowest final stat.
    If tied, pick the route with the highest total stats.

    Args:
        stats (dict[str, int]): Current health, hunger, and thirst.
        scenarios (list[dict[str, dict[str, int]]]): Scenarios in
            order, with choice names and their stat changes.

    Returns:
        dict or None: The choices and final stats for the best
            surviving route, or None if no route survives.

    Side effects:
        None. The original stats stay unchanged.

    Techniques demonstrated:
        Key function with max().
    """
    for stat in ("health", "hunger", "thirst"):
        if stats[stat] <= 0:
            return None

    routes = [{"choices": [], "stats": stats.copy()}]

    for scenario in scenarios:
        surviving_routes = []

        for route in routes:
            for choice in scenario:
                predicted = route["stats"].copy()
                update_stats(predicted, scenario[choice])

                survives = True

                for stat in ("health", "hunger", "thirst"):
                    if predicted[stat] == 0:
                        survives = False

                if survives:
                    surviving_routes.append({
                        "choices": route["choices"] + [choice],
                        "stats": predicted
                    })

        if not surviving_routes:
            return None

        routes = surviving_routes

    return max(
        routes,
        key=lambda route: (
            min(route["stats"].values()),
            sum(route["stats"].values())
        )
    )