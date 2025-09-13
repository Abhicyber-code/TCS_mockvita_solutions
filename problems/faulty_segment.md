# FaultySegment Problem

## Problem Description

Gagan, along with his friend, recently launched a small firm that manufactures basic calculators, which use seven-segment displays to show results.

One day, an employee brought a faulty calculator to Gagan, reporting that it was giving incorrect results due to a software glitch. After analysing its behaviour, Gagan discovered that it wasn't a software issue but rather a flaw in the 7-segment display, where one of the LEDs was malfunctioning.

The calculator has buttons for digits 0-9 and symbols +, -, %, =, and *. These display as 7-segment patterns in a 3x3 matrix format.

## 7-Segment Display Patterns

```
 0     1     2     3     4     5     6     7     8     9
 _           _     _           _     _     _     _     _ 
| |     |    _|    _|   |_|   |_    |_      |   |_|   |_|
|_|     |   |_     _|     |    _|   |_|     |   |_|    _|

 +     -     *     %     =
              
 +     -     *     %     =
```

## Problem Requirements

Given an equation and its current display, determine which character position needs to be toggled (one LED change) to make the equation mathematically correct.

**Important Notes:**
- Solve equations left to right (no operator precedence)
- RHS and equals symbol are guaranteed correct
- RHS contains no operators
- Only one solution exists per test case

## Input Format
- First line: N (number of characters in equation)
- Next 3 lines: 7-segment display representation

## Output Format
Position of the faulty character (1-indexed)

## Constraints
- 5 <= N <= 30

## Examples

### Example 1
**Input:**
```
5
       _     _ 
  ||_  _| _ |_|
  ||  |_  _  _|
```

**Output:**
```
1
```

**Explanation:**
Current equation: 1+2 = 9 (incorrect)
Corrected equation: 7+2 = 9 (correct, by changing position 1)

### Example 2  
**Input:**
```
6
 _     _          
 _||_  _| _   |  |
|_ |   _| _   |  |
```

**Output:**
```
3
```

**Explanation:**
Current equation: 2+3=11 (incorrect)
Corrected equation: 2+9=11 (correct, by changing position 3)

## Key Concepts

1. **Pattern Recognition**: Matching 3x3 patterns to characters
2. **LED Toggle**: Finding characters that differ by exactly one LED
3. **Expression Evaluation**: Computing mathematical expressions left-to-right
4. **Error Correction**: Identifying which change makes the equation valid