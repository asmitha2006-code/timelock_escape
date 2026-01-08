import random
from collections import deque

##---GAME SETTINGS--

ROWS=5
COLS=5
UNDO_LIMIT=3
LOCK_DURATION = 3   

EMPTY="."
LOCKED="#"
START="S"
EXIT="E"

##-----------------------

def create_grid():
    grid=[[EMPTY for _ in range(COLS)]for _ in range(ROWS)]
    grid[0][0]=START
    grid[ROWS-1][COLS-1]=EXIT
    return grid


def print_grid(grid,player_pos):
    print("\n GRID")
    for i in range(ROWS):
        for j in range(COLS):
            if (i,j)==player_pos:
                print("P",end=" ")
            else:
                print(grid[i][j],end=" ")
        print()
    print()


def get_neighbours(r,c):
    directions=[(-1,0),(1,0),(0,1),(0,-1)]
    for dr,dc in directions:
        nr,nc=r+dr,c+dc
        if 0<=nr<ROWS and 0<=nc<COLS:
            yield nr,nc


def bfs_path_exists(grid,start,end):
    queue=deque([start])
    visited=set([start])
    while queue:
        r,c=queue.popleft()
        if (r,c)==end:
            return True
        for nr,nc in get_neighbours(r,c):
            if (nr,nc) not in visited and grid[nr][nc]!=LOCKED:
                visited.add((nr,nc))
                queue.append((nr,nc))
    return False


def lock_random_cell(grid,player_pos,lock_queue):
    empty_cells=[]
    for i in range(ROWS):
        for j in range(COLS):
            if grid[i][j]==EMPTY and (i,j)!=player_pos:
                empty_cells.append((i,j))
    if empty_cells:
        r,c=random.choice(empty_cells)
        grid[r][c]=LOCKED
        lock_queue.append((r, c, LOCK_DURATION))


def update_locks(grid,lock_queue):
    for i in range(len(lock_queue)):
        r,c,time_left=lock_queue.popleft()
        time_left-=1
        if time_left==0:
            grid[r][c]=EMPTY
        else:
            lock_queue.append((r,c,time_left))


def main():
    grid=create_grid()
    player_pos=(0,0)
    exit_pos=(ROWS-1,COLS-1)
    lock_queue = deque()


    move_stack=[]
    undo_left=UNDO_LIMIT

    print("\n🎮👾WELCOME TO TIMELOCK ESCAPE👾🎮")
    print("Reach the exit(E) before the path gets locked")
    print("CONTOLS:W A S D | UNDO:U | QUIT:Q")

    while True:
        print_grid(grid,player_pos)
        print(f"Undo left:{undo_left}")

        if player_pos==exit_pos:
            print("YOU ESCAPED!YOU WON!!🥳")
            break

        if not bfs_path_exists(grid,player_pos,exit_pos):
            print("❌No path remains to exit.GAME OVER")
            break

        move=input("Move:").upper()

        if move=="Q":
            print("Game exited")
            break
        
        if move=="U":
            if undo_left>0 and move_stack:
                player_pos=move_stack.pop()
                undo_left-=1
                print("MOVE UNDONE↩️")
            else:
                print("No undo available")
                continue

        direction_map={
            "W":(-1,0),
            "S":(1,0),
            "A":(0,-1),
            "D":(0,1),
        }

        if move not in direction_map:
            print("Invalid move")
            continue

        dr,dc=direction_map[move]
        nr,nc=player_pos[0]+dr,player_pos[1]+dc

        if 0<=nr<ROWS and 0<=nc<COLS and grid[nr][nc]!=LOCKED:
            move_stack.append(player_pos)
            player_pos=(nr,nc)
            lock_random_cell(grid, player_pos, lock_queue)
            update_locks(grid, lock_queue)

        else:
            print("❌Invalid move or path locked!")


if __name__=="__main__":
    main()

