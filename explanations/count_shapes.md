# CountTheShapes - Detailed Explanation

## 🎯 Problem Understanding

This is a **graph theory** problem about finding cycles (closed loops) in an undirected graph formed by line segments.

### Key Concepts for Beginners:

1. **Graph**: A collection of points (vertices) connected by lines (edges)
2. **Cycle**: A closed path that starts and ends at the same vertex
3. **Connected Components**: Separate groups of connected vertices
4. **Planar Graph**: A graph that can be drawn without edge crossings

## 🗺️ Problem Mapping

### Real World → Graph Theory
- **Line Segments** → **Edges** in graph
- **Intersection Points** → **Vertices** in graph  
- **Closed Figures** → **Cycles** in graph

## 🧠 Algorithm Approaches

### Method 1: Euler's Formula (Used in Solution)
For a connected planar graph:
```
Cycles = Edges - Vertices + Connected Components
```

**Why this works:**
- Each cycle adds exactly one "face" to the planar graph
- Euler's formula: V - E + F = 2 (for connected graphs)
- Rearranging: F = E - V + 2
- Cycles = F - 1 (subtract the outer infinite face)

### Method 2: DFS-Based Cycle Detection
```python
def find_cycles_dfs():
    visited_edges = set()
    cycle_count = 0
    
    for each_edge in edges:
        if edge not in visited_edges:
            if dfs_finds_cycle(edge):
                cycle_count += 1
                mark_cycle_edges_as_visited()
    
    return cycle_count
```

## 📊 Step-by-Step Solution

### Step 1: Build Graph from Line Segments
```python
graph = defaultdict(set)
edges = set()

for line in input_lines:
    x1, y1, x2, y2 = map(int, line.split())
    p1, p2 = (x1, y1), (x2, y2)
    
    # Add bidirectional edge
    graph[p1].add(p2)
    graph[p2].add(p1)
    
    # Store unique edge
    edge = tuple(sorted([p1, p2]))
    edges.add(edge)
```

### Step 2: Find Connected Components
```python
def count_components():
    visited = set()
    components = 0
    
    def dfs(node):
        visited.add(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                dfs(neighbor)
    
    for node in all_nodes:
        if node not in visited:
            components += 1
            dfs(node)
    
    return components
```

### Step 3: Apply Euler's Formula
```python
cycles = len(edges) - len(vertices) + components
```

## 🔍 Example Walkthrough

### Example 1 Analysis:
```
15 line segments
→ 15 edges in graph
→ Count unique intersection points (vertices)
→ Count connected components
→ Apply formula: cycles = 15 - vertices + components
```

Let's trace through:
- **Edges**: 15 (given)
- **Vertices**: Count unique endpoints and intersections
- **Components**: Use DFS to count separate groups
- **Result**: 3 cycles

## 💡 Key Insights

### Why Euler's Formula Works Here:
1. **Planar Graph**: Line segments on 2D plane don't cross except at endpoints
2. **Simple Graph**: No multiple edges between same vertices
3. **Undirected**: Line segments can be traversed in both directions

### Graph Properties:
- **Vertices**: All unique endpoints of line segments
- **Edges**: All line segments (each connecting two vertices)
- **Faces**: Regions enclosed by cycles + outer infinite region

## 🚀 Tips for Beginners

### Understanding Graphs:
1. **Draw It**: Visualize the line segments as a network
2. **Count Carefully**: Make sure vertices are unique points
3. **Components**: Some line segments might be isolated

### Debugging Strategy:
```python
print(f"Edges: {len(edges)}")
print(f"Vertices: {len(all_nodes)}")
print(f"Components: {components}")
print(f"Cycles: {cycles}")
```

## 🔧 Alternative Approaches

### Method 1: Manual Cycle Detection
```python
def find_all_cycles():
    cycles = []
    
    def dfs_cycle(start, current, path):
        if current == start and len(path) > 2:
            cycles.append(path[:])
            return
        
        for neighbor in graph[current]:
            if neighbor not in path[1:]:  # Avoid immediate backtrack
                dfs_cycle(start, neighbor, path + [neighbor])
    
    return len(cycles)
```

### Method 2: Union-Find with Cycle Detection
```python
class UnionFind:
    def union(self, x, y):
        if self.find(x) == self.find(y):
            return True  # Cycle detected
        # Regular union operation
        return False
```

## 📈 Complexity Analysis

### Euler's Formula Approach:
- **Time**: O(E + V) where E = edges, V = vertices
- **Space**: O(E + V) for graph storage

### DFS Approach:
- **Time**: O(E × V) in worst case
- **Space**: O(E + V) for graph + recursion stack

## 🚨 Common Mistakes

1. **Double Counting**: Edges should be undirected (store once)
2. **Vertex Identification**: Floating point precision issues
3. **Component Counting**: Missing isolated vertices/edges
4. **Formula Application**: Wrong sign or missing components

## 🎓 Related Concepts

- **Minimum Spanning Tree**: Finding tree with minimum edges
- **Graph Connectivity**: Checking if graph is connected
- **Planar Graph Theory**: Kuratowski's theorem
- **Topological Sorting**: For directed acyclic graphs