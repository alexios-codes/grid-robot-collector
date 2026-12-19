# Grid Robot Collector (BFS & Sweep)

This specific program is a collector robot. The robot's goal is to collect all the available items from a world in the form of a grid that contains items to collect (`*`), free cells (`.`) and obstacles (`#`). The world is read from `world.txt`.

## Usage instructions

```
python robot_mid.py
```

To run the program you will need to enter the strategy with which you would like the robot to collect the items from the world.

### Strategy options

- **BFS** – Breadth-first search (usually faster and more effective)
- **SWEEP** – Scans the whole world serially, jumping over the obstacles

### Output

At the start, the initial state of the world will be displayed. After choosing the strategy, that is while it runs, the program will display the current state of the world every 10 moves of the robot. Also, every time the robot collects an item, the position where it was collected is printed.

Then, a message will be displayed about whether the robot managed to collect all the items successfully or whether it used up all the available steps (80) without collecting all the items. In both cases, at the end and also every 10 steps, the final score, the number of steps and the strategy that was used will be displayed. Finally, the final state of the world after the collection will be displayed.
