# Yttrailium
*A Wilderness Survival Adventure Game*

**Group Name:** Yttrium

**Group Members:**
- Marcos Rauda Zelaya
- Morgan Fields
- Milo Gill
- Daniella Cabatbat

## 1. Purpose of Each File

| File | Purpose |
|---|---|
| `GameStart` | Holds the starting point of the game with a brief introduction to the premise. Gives the player the option to accept and start the game when they are ready. |
| `debuff.py` | Calculates the immediate and lasting effects of damage, along with the reduction of damage when using a remedy found along the player's journey. |
| `scenarios.py` | Presents scenarios to the player, displays available choices and their outcomes, updates player statistics, tracks travel progress, and initializes the game. |
| `player_stats.py` | Adjusts player statistics based on the outcomes of their choices while keeping values within the allowed range. Also contains `find_survival_route()`, which evaluates possible combinations of choices to identify a route that allows the player to survive. |
| `distance_remain.py` | Calculates the remaining distance between the player's current progress and their final destination. |

## 2. How to Run the Program

1. Download or clone the Yttrium GitHub repository.
2. Make sure all required Python files are saved in the same directory.
3. Open a terminal in the project directory.
4. Run the following command:

   ```bash
   python scenarios.py
   ```

5. Enter "yes" once you understand the basic rules and premise, if prompted.

## 3. How to Use the Program and Interpret Its Output

### Game Objective

The player is stranded somewhere in the wilderness and must find their way to safety. Throughout the journey, the player encounters obstacles and scenarios that require them to make decisions. Each decision has consequences that can either help or hinder their survival.

The player has ten turns to escape the forest. To win, they must maintain their health, hunger, and thirst above the required survival thresholds by the end of their journey.

### Player Statistics

The player must keep track of their survival statistics, which contribute to the effectiveness and safety of their journey.

The player also has resources that can help maintain their statistics throughout the game, such as food, water, and supplies.

### Game Mechanics

- Players encounter different scenarios throughout their journey.
- Each scenario presents choices with different outcomes and consequences.
- Choices can increase or decrease the player's statistics.
- Players can find resources that help them maintain their survival statistics.
- Certain conditions can cause lasting damage if left untreated.
- Players must manage their resources and make decisions carefully to survive.

### Winning and Losing

Players must successfully navigate their journey while maintaining their essential survival statistics. If their health, hunger, or thirst reaches an unacceptable level, they risk losing the game.

## 4. Annotated Bibliography

**Emoji Combos. (n.d.). Forest text art.** https://emojicombos.com/forest

This source was used to find a base template for the forest ASCII design used in the `GameStart` file for setting and ambiance. The original design was slightly modified to fit the game's presentation.

## 5. Attribution

The following table identifies each function or method, its primary author, and the programming techniques demonstrated.

| Method/Function | Primary Author | Techniques Demonstrated |
|---|---|---|
| `debuff` | Milo Gill | Optional parameters |
| `welcome_screen` | Milo Gill | Dictionary/List comprehension |
| `update_stats` | Morgan Fields | Sequence unpacking |
| `find_survival_route` | Morgan Fields | Key function with `max()` |
| `check_loss` | Marcos Rauda Zelaya | Sequence iteration |
| `distance_remaining` | Daniella Cabatbat | Conditional expressions |
| `progression` | Marcos Rauda Zelaya | Sequence unpacking |
