from collections import deque

#Definition of world size, naming for empty cells, obstacles and items.
ROWS, COLS = 10, 10
EMPTY, OBST, ITEM = ".", "#", "*"

#Our own function instead of the forbidden split.
def convert_to_list(string):
   LIST=[]
   temp_word=''
   for character in string:
      if character==' ' or character=='\n':
         if temp_word!='':
            LIST.append(temp_word)
            temp_word=''
      else:
         temp_word+=character

   if temp_word!='': #So that the last word is added too, since it has no space or enter on its right.
      LIST.append(temp_word)
   return LIST

#Loading the world
def load_world(path: str) -> list[list[str]]:
    world = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            row = line.strip()
            row = convert_to_list(row)
            if row:
                world.append(row)  
    assert len(world) == ROWS and all(len(r) == COLS for r in world), "Wrong dimensions in world.txt"
    valid = {EMPTY, OBST, ITEM}
    for r in world:
        for s in r:
            assert s in valid, f"Invalid symbol: {s}"            
    return world

#Initial printing of the world.
def print_world(world: list[list[str]], r: int, c: int) -> None:
    for i in range(ROWS):
        line = []
        for j in range(COLS):
            line.append("R" if (i, j) == (r, c) else world[i][j])
        print(" ".join(line))
    print()

def in_bounds(r: int, c: int) -> bool:
    # Fixed: changed 'o' to '0'
    return 0 <= r < ROWS and 0 <= c < COLS

#Finding valid neighboring cells (within bounds and not obstacles).
def neighbors(world, r, c):
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = r + dr, c + dc
        if in_bounds(nr, nc) and world[nr][nc] != OBST:
            yield nr, nc

#Required BFS. Finding the shortest path to the nearest item.
def bfs_path_to_nearest_item(world, start):
    queue = deque([(start, [])])
    visited = {start}
    while queue:
        (current_r, current_c), path = queue.popleft()#We remove the first coordinates-path pair and examine it.
        if world[current_r][current_c] == ITEM:
            return path #If the position it is at is an item, it returns the path to it.

        for nr, nc in neighbors(world, current_r, current_c): #We examine the neighboring cells.
            if (nr, nc) not in visited:
                visited.add((nr, nc))
                new_path = path + [(nr, nc)]
                queue.append(((nr, nc), new_path))
    
    return [] #The world is empty/there are items but they are not reachable.

#Calculation of the next move for BFS.
def next_step_bfs(world, pos):
    path = bfs_path_to_nearest_item(world, pos)
    return path[0] if path else pos

#Calculation of the next move for sweep.
#Different from the one you gave us - This version correctly changes rows and "jumps" over the obstacles.
def next_step_sweep(world, r, c):
    next_r, next_c= r, c + 1
    while True:
        if next_c >= COLS: #If it has reached the end of the row.
            next_r+=1 #We go to the row below.
            next_c=0 #To the left edge (That is position 0).

        if next_r >= ROWS: #If it has reached the end of the world
            return r, c

        if world[next_r][next_c] != OBST: #If the position it is at is not an obstacle
            return next_r, next_c
        
        next_c += 1

#"Main" run function.
def run(world, strategy, verbose_every=10):
    r, c = 0, 0
    score, steps = 0, 0
    
    while steps < 80:
        if world[r][c] == ITEM:
            world[r][c] = EMPTY
            score += 1
            print(f'Location of collected item: {r},{c}')
            print()
            
        if not any(ITEM in row for row in world):
            break

        if strategy.upper() == "BFS":
            nr, nc = next_step_bfs(world, (r, c))
            r, c = (nr, nc)
        else:
            r, c = next_step_sweep(world, r, c)
        
        steps += 1
        
        if verbose_every and steps % verbose_every == 0:
            print(f"Step {steps} | Pos=({r},{c}) | Score={score} | Strat={strategy.upper()}")
            print_world(world, r, c)
            
    if steps==80:
        print('-----------------------------------------------------------')
        print('THE ROBOT FAILED TO FIND ALL THE ITEMS ON TIME. TERMINATION DUE TO EXHAUSTION OF STEPS.')
        print(f"Final score: {score}, Steps: {steps}, Strategy: {strategy.upper()} \nThe final form of the world after the collection:")
        print_world(world, 0, 0)
    else:
        print('-----------------------------------------------------------')
        print('THE ROBOT MANAGED TO COLLECT ALL THE ITEMS ON TIME.')
        print()
        print(f"Final score: {score}, Steps: {steps}, Strategy: {strategy.upper()} \nThe final form of the world after the collection:")
        print_world(world, 0, 0)

#---MAIN---    
kosmos = load_world("world.txt")
print("INITIAL WORLD"),print_world(kosmos,0,0)
stratigiki=str(input('Enter the strategy you want to use for the collection (BFS or SWEEP): '))

while stratigiki.upper() != 'BFS' and stratigiki.upper() != 'SWEEP': #Checking that the strategy input is correct
    print('Wrong strategy input!')
    stratigiki=input('Enter the strategy you want to use for the collection (BFS or SWEEP): ')

run(kosmos, stratigiki, verbose_every=10)



