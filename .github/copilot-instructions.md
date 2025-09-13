# Magic Stars Intensity - Python Solution

This project contains a Python script that solves the Magic Stars Intensity problem from TCS programming competitions.

## Project Structure

- `magic_stars_intensity.py` - Main solution script

## Problem Description

The script processes magical lines on a 2D grid and calculates the intensity of K-stars (intersection points where exactly K lines meet).

## Usage

Run the script with input piped from stdin:

```bash
python magic_stars_intensity.py < input.txt
```

Or provide input directly:

```bash
echo "7
4 2 4 6
6 5 6 7
1 3 3 5
3 5 4 4
3 3 7 7
2 2 2 5
4 4 5 3
4" | python magic_stars_intensity.py
```

## Algorithm

1. Parse input lines and convert to coordinate pairs
2. Generate all integer grid points on each line using GCD-based stepping
3. Find intersection points where exactly K lines meet
4. Calculate intensity based on minimum cell counts from star to line endpoints
5. Sum all K-star intensities

## Testing

The solution has been verified against the provided test cases:

- Example 1: Expected 1, Got 1 ✓
- Example 2: Expected 4, Got 4 ✓
