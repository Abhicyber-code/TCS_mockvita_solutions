# CountTheShapes Problem

## Problem Description

In today's class, little Aadhya learned about closed figures, allowing her to differentiate between shapes that are closed and those that are not.

She was tasked with identifying closed shapes formed from a given set of line segments. Given a set of line segments that only intersect at their endpoints, determine the total number of closed figures formed.

**Note**: No more than 2 lines will intersect at a point. Some line segments may not intersect at all.

## Input Format
- First line: N (number of line segments)
- Next N lines: x1 y1 x2 y2 (coordinates of line segment endpoints)

## Output Format
Single integer denoting the number of closed figures formed.

## Constraints
- 1 <= N <= 1000
- 0 <= x, y <= 100

## Examples

### Example 1
**Input:**
```
15
0 0 1 0
3 1 3 3
3 3 1 3
5 3 4 3
5 4 6 4
1 0 0 1
0 1 0 0
1 1 3 1
6 4 6 3
1 3 1 1
4 1 5 1
6 3 6 2
5 1 5 3
3 0 4 0
4 3 4 1
```

**Output:**
```
3
```

**Explanation:**
The given lines form 3 closed figures when represented on a 2D plane.

### Example 2
**Input:**
```
15
0 0 6 0
6 0 6 6
6 6 0 6
0 6 0 0
1 1 3 1
3 1 3 4
3 4 1 4
1 4 1 1
4 4 5 4
5 4 5 5
5 5 4 5
4 5 4 4
0 7 6 7
6 7 3 9
3 9 0 7
```

**Output:**
```
4
```

**Explanation:**
Four distinct closed figures are formed: three rectangular shapes and one triangular shape.

### Example 3
**Input:**
```
14
2 1 2 0
0 6 6 3
0 3 5 3
5 3 5 0
1 2 1 0
1 0 0 0
0 0 0 3
2 0 3 0
3 0 3 1
3 1 2 1
5 0 4 0
4 0 4 2
4 2 1 2
0 4 5 4
```

**Output:**
```
2
```

**Explanation:**
Two closed figures are formed by the given line segments.

## Key Concepts

1. **Closed Figure**: A shape where you can start at any point and return to the same point by following connected line segments
2. **Graph Theory**: Line segments form edges, intersection points form vertices
3. **Cycle Detection**: Finding loops in an undirected graph
4. **Euler's Formula**: For planar graphs, Cycles = Edges - Vertices + Connected Components