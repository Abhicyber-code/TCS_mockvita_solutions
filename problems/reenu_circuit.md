# ReenuCircuit Problem

## Problem Description

Reenu is an electrical engineer who frequently designs new circuits. She constructs circuits using two types of resistors: horizontal and vertical, along with a junction. In each circuit, there are two positions: an opening and a closing. The circuit is connected to the power supply at the opening position, and the current flows through the resistors and junctions until it reaches the closing position.

## Circuit Components

- **Vertical resistor**: Represented by "|" (pipe), has 1 unit of resistance
- **Horizontal resistor**: Represented by "-" (hyphen), has 1 unit of resistance  
- **Junction**: Represented by "+" (plus), has negligible resistance
- **Terminal**: Represented by "." (period), connection points

## Resistance Rules

- **Series connection**: RT = R1 + R2
- **Parallel connection**: 1/RT = 1/R1 + 1/R2

Power can only flow:
- Vertically (up or down) if a vertical resistor is present
- Horizontally (left or right) if a horizontal resistor is present
- The junction connects all four sides

## Input Format
- First line: N (number of rows/columns in the matrix)
- Next N lines: Circuit representation as a matrix

## Output Format
Total resistance of the circuit between opening and closing positions.

## Constraints
- 3 <= N <= 10

## Examples

### Example 1
**Input:**
```
4
.-+-
--|-
+-+-
|-+.
```

**Output:**
```
2
```

**Explanation:**
Two resistors in series, total resistance = 1 + 1 = 2 units.

### Example 2
**Input:**
```
5
.-+-+
--|-|
--|-|
--|-|
--+-.
```

**Output:**
```
3
```

**Explanation:**
Complex parallel/series combination results in equivalent resistance of 3 units.

## Circuit Analysis Steps

1. Identify terminals (marked with '.')
2. Trace possible current paths between terminals
3. Identify series and parallel combinations
4. Apply resistance formulas to find equivalent resistance
5. Calculate total resistance between terminals