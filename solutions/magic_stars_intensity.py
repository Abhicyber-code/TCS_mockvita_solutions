# Magic Stars Intensity Problem Solution
# Reads input, processes lines, finds K-stars, and computes total intensity as per the problem statement.

def main():
    import sys
    import math
    from collections import defaultdict
    import itertools

    input_lines = []
    for line in sys.stdin:
        input_lines.append(line.strip())
    
    N = int(input_lines[0])
    lines = []
    for i in range(1, N+1):
        x1, y1, x2, y2 = map(int, input_lines[i].split())
        lines.append(((x1, y1), (x2, y2)))
    K = int(input_lines[N+1])

    # Helper to get all integer points on a line (including endpoints)
    def get_points_on_line(p1, p2):
        x1, y1 = p1
        x2, y2 = p2
        points = []
        dx = x2 - x1
        dy = y2 - y1
        gcd = math.gcd(abs(dx), abs(dy))
        if gcd == 0:
            return [(x1, y1)]
        step_x = dx // gcd
        step_y = dy // gcd
        for i in range(gcd+1):
            points.append((x1 + i*step_x, y1 + i*step_y))
        return points

    # Map each line to its set of points
    line_points = []
    for p1, p2 in lines:
        pts = get_points_on_line(p1, p2)
        line_points.append(set(pts))

    # Find all intersection points and which lines pass through them
    point_to_lines = defaultdict(list)
    for idx, pts in enumerate(line_points):
        for pt in pts:
            point_to_lines[pt].append(idx)

    # For each point, if exactly K lines pass through, it's a K-star
    total_intensity = 0
    for pt, idxs in point_to_lines.items():
        if len(idxs) == K:
            # For each line, count cells from pt to end in both directions
            min_cells = []
            for line_idx in idxs:
                p1, p2 = lines[line_idx]
                pts = get_points_on_line(p1, p2)
                if pt == pts[0]:
                    min_cells.append(len(pts)-1)
                elif pt == pts[-1]:
                    min_cells.append(len(pts)-1)
                else:
                    # pt is somewhere in the middle, split both sides
                    i = pts.index(pt)
                    min_cells.append(i)
                    min_cells.append(len(pts)-1-i)
            intensity = min(min_cells)
            total_intensity += intensity
    print(total_intensity)
    sys.stdout.flush()

if __name__ == "__main__":
    main()
