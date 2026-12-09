#!/usr/bin/env python3
"""64-Maze Blitz: exact shortest-path solver for batches of grid mazes.

Reads the one batch file in /input and writes one answer per maze to
/output/<id>.out: the fewest 4-directional steps from 'S' to 'E', or -1
when 'E' cannot be reached.

Method: bidirectional breadth-first search over a flat grid padded with
walls. The two searches expand level by level, always growing the side
whose frontier is shallower, and stop once the two frontier depths add
up to the best meeting found, which proves no shorter path is left.
Wide open mazes then cost about half the cells of a one-sided search.
"""

import os

WALL = 35  # ord('#')


def shortest(grid, width, size, start, end):
    """Fewest steps from start to end on a flat padded grid, or -1."""
    wall = WALL
    dist_f = [-1] * size
    dist_b = [-1] * size
    dist_f[start] = 0
    dist_b[end] = 0
    qf = [start]
    qb = [end]
    qf_append = qf.append
    qb_append = qb.append
    hf = 0
    hb = 0
    nf = 1
    nb = 1
    df = 0
    db = 0
    best = -1
    while hf < len(qf) and hb < len(qb):
        if best >= 0 and df + db >= best:
            return best
        if df < db or (df == db and nf <= nb):
            nd = df + 1
            for _ in range(nf):
                u = qf[hf]
                hf += 1
                v = u - width
                if dist_f[v] < 0 and grid[v] != wall:
                    dist_f[v] = nd
                    qf_append(v)
                    d = dist_b[v]
                    if d >= 0 and (best < 0 or nd + d < best):
                        best = nd + d
                v = u + width
                if dist_f[v] < 0 and grid[v] != wall:
                    dist_f[v] = nd
                    qf_append(v)
                    d = dist_b[v]
                    if d >= 0 and (best < 0 or nd + d < best):
                        best = nd + d
                v = u - 1
                if dist_f[v] < 0 and grid[v] != wall:
                    dist_f[v] = nd
                    qf_append(v)
                    d = dist_b[v]
                    if d >= 0 and (best < 0 or nd + d < best):
                        best = nd + d
                v = u + 1
                if dist_f[v] < 0 and grid[v] != wall:
                    dist_f[v] = nd
                    qf_append(v)
                    d = dist_b[v]
                    if d >= 0 and (best < 0 or nd + d < best):
                        best = nd + d
            nf = len(qf) - hf
            df = nd
        else:
            nd = db + 1
            for _ in range(nb):
                u = qb[hb]
                hb += 1
                v = u - width
                if dist_b[v] < 0 and grid[v] != wall:
                    dist_b[v] = nd
                    qb_append(v)
                    d = dist_f[v]
                    if d >= 0 and (best < 0 or nd + d < best):
                        best = nd + d
                v = u + width
                if dist_b[v] < 0 and grid[v] != wall:
                    dist_b[v] = nd
                    qb_append(v)
                    d = dist_f[v]
                    if d >= 0 and (best < 0 or nd + d < best):
                        best = nd + d
                v = u - 1
                if dist_b[v] < 0 and grid[v] != wall:
                    dist_b[v] = nd
                    qb_append(v)
                    d = dist_f[v]
                    if d >= 0 and (best < 0 or nd + d < best):
                        best = nd + d
                v = u + 1
                if dist_b[v] < 0 and grid[v] != wall:
                    dist_b[v] = nd
                    qb_append(v)
                    d = dist_f[v]
                    if d >= 0 and (best < 0 or nd + d < best):
                        best = nd + d
            nb = len(qb) - hb
            db = nd
    return best

def solve_batch(data):
    """Parse one batch file and return the answers, one per maze."""
    lines = data.split(b'\n')
    total = int(lines[0])
    pos = 1
    answers = []
    for _ in range(total):
        rows, cols = (int(x) for x in lines[pos].split())
        pos += 1
        width = cols + 2
        size = (rows + 2) * width
        grid = bytearray(b'#' * size)
        for r in range(rows):
            row = lines[pos]
            pos += 1
            base = (r + 1) * width + 1
            grid[base:base + cols] = row
        start = grid.find(b'S')
        end = grid.find(b'E')
        answers.append(str(shortest(grid, width, size, start, end)))
    return answers


def main():
    in_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    names = sorted(os.listdir(in_dir))
    name = next((n for n in names if n.endswith('.in')), names[0])
    with open(os.path.join(in_dir, name), 'rb') as fh:
        data = fh.read()
    answers = solve_batch(data)
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + '.out' if name.endswith('.in') else name + '.out'
    with open(os.path.join(out_dir, out_name), 'wb') as fh:
        fh.write(('\n'.join(answers) + '\n').encode('ascii'))


if __name__ == '__main__':
    main()
