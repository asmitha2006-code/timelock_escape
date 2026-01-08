# timelock_escape
### Description

TimeLock Escape is a console-based Python game where the player must reach the exit before the grid becomes too dangerous to traverse.

The game dynamically locks and unlocks cells over time, forcing the player to think strategically.
It demonstrates practical usage of Data Structures and Algorithms (DSA) in a grid-based game environment.

### Game Rules

The grid is 5 × 5
Player starts at S (Start)
Goal is to reach E (Exit)
After every move, a random cell gets locked
Locked cells automatically unlock after a fixed number of moves
If no valid path exists → Game Over
Player has limited undo moves

### Controls
**Key**  **Action**

W	        Move Up
S	        Move Down
A      	  Move Left
D    	    Move Right
U	        Undo last move
Q	        Quit game


### Data Structures & Algorithms Used
## Breadth-First Search (BFS)

Used to check whether a valid path exists from the player to the exit.
Prevents unwinnable game states.

## Queue – Timed Locking System

Locked cells remain blocked for a fixed number of moves.
A queue stores locked cells along with their remaining lock duration.
After each move:
 Lock timers are updated
 Cells automatically unlock when the timer expires.

## Stack – Undo Functionality

Stores previous player positions.
Allows the player to undo a limited number of moves.

## Symbols Used
***Symbol***	***Meaning***
P	              Player
S	              Start
E	              Exit
.	              Empty cell
#	              Locked cell

## How to Run

--Ensure Python 3.x is installed
--Save the file as:
timelock_escape.py
--Run:
python timelock_escape.py

## Features

Dynamic grid with timed locking and unlocking
Queue-based time management
BFS-based path validation
Stack-based undo system
Clean and readable game loop

## Future Enhancements

Implement Dijkstra’s Algorithm for cost-based pathfinding to compute the safest route to the exit

## Learning Outcomes

****This project helps in understanding:****
BFS in grid traversal
Queue usage for time-based events
Stack usage for undo systems
Game state management

