# CountTheShapes Problem Solution
# Finds the number of closed figures formed by line segments

def main():
    import sys
    from collections import defaultdict
    
    input_data = sys.stdin.read().strip().split('\n')
    N = int(input_data[0])
    
    # Build graph from line segments
    graph = defaultdict(set)
    edges = set()
    
    for i in range(1, N+1):
        x1, y1, x2, y2 = map(int, input_data[i].split())
        p1 = (x1, y1)
        p2 = (x2, y2)
        
        # Add bidirectional edges
        graph[p1].add(p2)
        graph[p2].add(p1)
        
        # Store edge for cycle detection
        edge = tuple(sorted([p1, p2]))
        edges.add(edge)
    
    # Use Union-Find to count cycles
    # Number of cycles = Number of edges - Number of nodes + Number of connected components
    
    # Find connected components
    visited = set()
    components = 0
    
    def dfs(node):
        visited.add(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                dfs(neighbor)
    
    all_nodes = set()
    for edge in edges:
        all_nodes.add(edge[0])
        all_nodes.add(edge[1])
    
    for node in all_nodes:
        if node not in visited:
            components += 1
            dfs(node)
    
    # Calculate cycles using Euler's formula for planar graphs
    # For each connected component: cycles = edges - nodes + 1
    # Total cycles = sum over all components
    
    cycles = len(edges) - len(all_nodes) + components
    
    print(cycles)
    sys.stdout.flush()

if __name__ == "__main__":
    main()
