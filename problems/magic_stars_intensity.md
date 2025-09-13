# Magic Stars Intensity Problem

## Problem Description

In the 1930s, King Krishnadevaraya, who had a great love for magic, kept a personal magician in his palace. Whenever he desired to witness a magical performance, he would command the magician to entertain him with his craft.

The magician constantly aimed to impress the king with new magical tricks. One day, he cast magical lines across the vast expanse of the palace floor, which was covered in tiles. Each tile is a square with sides of 1 unit length; thus, you can say the palace floor resembles a 2d plane.

Since these are magical lines, when they are drawn, they only align with the edges of the tiles or pass through their corners.

When these magical lines intersect, they create points of light called n-stars, where n ranges from 2 to 8. Each n-star forms when n lines intersect, and all these stars generate light.

## Intensity Calculation

For calculating the intensity of the star, there exist two cases:

### Case 1 - The line is only one side to the star
The star won't cut the line into two parts. The intensity = minimum number of cells these lines are touching from the point of star formation to the last.

### Case 2 - The line is two sides to the star  
The star cuts the line into two parts. The intensity = minimum number of cells these lines are touching from the point of star formation to the last on both sides.

## Input Format
- First line: N (number of magical lines)
- Next N lines: x1 y1 x2 y2 (coordinates of line endpoints)
- Last line: K (type of star to find)

## Output Format
Single integer representing the total intensity of all K-stars.

## Constraints
- 1 <= N <= 50
- 2 <= K <= 8
- 0 <= x, y <= 100
- Lines will not overlap either partially or completely

## Examples

### Example 1
**Input:**
```
7
4 2 4 6
6 5 6 7
1 3 3 5
3 5 4 4
3 3 7 7
2 2 2 5
4 4 5 3
4
```

**Output:**
```
1
```

**Explanation:**
The star formed at (4, 4) is a 4-star because it is created by 4 lines. The intensity is minimum (2, 1, 1, 2, 1, 3) = 1.

### Example 2
**Input:**
```
5
1 1 8 8
3 1 3 4
5 1 5 8
1 3 3 3
7 2 7 9
2
```

**Output:**
```
4
```

**Explanation:**
There are two 2-stars at positions (5, 5) and (7, 7). The intensity of star at (5, 5) is 3 and at (7, 7) is 1. Total = 3+1 = 4.