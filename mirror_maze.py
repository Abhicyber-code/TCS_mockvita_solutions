# MirrorMaze Problem Solution
# Finds the maximum number of cells that can be covered in a loop formed by reflected light beam

def main():
    import sys
    from collections import defaultdict
    
    input_data = sys.stdin.read().strip().split('\n')
    M, N = map(int, input_data[0].split())
    
    grid = []
    for i in range(1, M + 1):
        row = input_data[i].split()
        grid.append(row)
    
    # Directions: 0=up, 1=right, 2=down, 3=left
    directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]
    
    def get_next_direction(current_dir, mirror):
        """Get the new direction after hitting a mirror"""
        if mirror == '/':
            # Forward slash mirror: up<->right, down<->left
            if current_dir == 0:  # up -> right
                return 1
            elif current_dir == 1:  # right -> up
                return 0
            elif current_dir == 2:  # down -> left
                return 3
            elif current_dir == 3:  # left -> down
                return 2
        elif mirror == '\\':
            # Backward slash mirror: up<->left, down<->right
            if current_dir == 0:  # up -> left
                return 3
            elif current_dir == 1:  # right -> down
                return 2
            elif current_dir == 2:  # down -> right
                return 1
            elif current_dir == 3:  # left -> up
                return 0
        return current_dir
    
    def simulate_light(start_row, start_col, start_dir):
        """Simulate light beam starting from given position and direction"""
        visited_states = {}  # state -> index in path
        path = []
        
        row, col, direction = start_row, start_col, start_dir
        step = 0
        
        while True:
            # Check if we're out of bounds
            if row < 0 or row >= M or col < 0 or col >= N:
                return 0  # No loop formed
            
            # Current state (position + direction)
            state = (row, col, direction)
            
            # Check if we've been in this state before
            if state in visited_states:
                # Found a loop - count unique cells from the start of the loop
                loop_start = visited_states[state]
                loop_cells = set()
                for i in range(loop_start, len(path)):
                    loop_cells.add((path[i][0], path[i][1]))  # Add (row, col) only
                return len(loop_cells)
            
            visited_states[state] = step
            path.append(state)
            
            # Check current cell
            cell = grid[row][col]
            
            if cell in ['/', '\\']:
                # Hit a mirror - change direction
                direction = get_next_direction(direction, cell)
            elif cell == '0':
                # Empty cell - continue in same direction
                pass
            
            # Move to next position
            dr, dc = directions[direction]
            row += dr
            col += dc
            step += 1
            
            # Prevent infinite loops without cycles
            if step > M * N * 4:  # Maximum possible states
                return 0
    
    max_loop_size = 0
    
    # Try starting from each mirror in each direction
    for i in range(M):
        for j in range(N):
            if grid[i][j] in ['/', '\\']:
                # Try all 4 directions from this mirror
                for start_dir in range(4):
                    # Start simulation from adjacent cell in the given direction
                    dr, dc = directions[start_dir]
                    start_row = i + dr
                    start_col = j + dc
                    
                    loop_size = simulate_light(start_row, start_col, start_dir)
                    max_loop_size = max(max_loop_size, loop_size)
    
    print(max_loop_size)
    sys.stdout.flush()

if __name__ == "__main__":
    main()
