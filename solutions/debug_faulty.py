# FaultySegment Debug Version
def main():
    import sys
    
    input_data = sys.stdin.read().strip().split('\n')
    N = int(input_data[0])
    
    # Read the 3 lines of 7-segment display
    line1 = input_data[1] if len(input_data) > 1 else ''
    line2 = input_data[2] if len(input_data) > 2 else ''  
    line3 = input_data[3] if len(input_data) > 3 else ''
    
    print(f"N = {N}")
    print(f"Line1: '{line1}'")
    print(f"Line2: '{line2}'")
    print(f"Line3: '{line3}'")
    
    # Extract characters
    for i in range(N):
        start = i * 3
        end = start + 3
        char1 = line1[start:end] if start < len(line1) else '   '
        char2 = line2[start:end] if start < len(line2) else '   '
        char3 = line3[start:end] if start < len(line3) else '   '
        print(f"Char {i}: '{char1}' '{char2}' '{char3}'")

if __name__ == "__main__":
    main()
