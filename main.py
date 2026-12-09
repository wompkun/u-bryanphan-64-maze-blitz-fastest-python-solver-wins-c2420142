"""64-Maze Blitz — fastest Python maze solver.

Reads one batch of mazes from /input/<id>.in, writes one shortest-path
distance per maze to /output/<id>.out. Python 3.13, standard library
only, no network, no stdin.

Design (layer-by-layer BFS over one flat padded grid per maze):
  * the grid is a single bytearray padded with '#' on all four sides, so
    a neighbour is index +/-1 or +/-stride with no bounds check
  * the grid itself is the visited set: a visited cell is overwritten
    with '#', so the neighbour test is a single byte compare
  * the frontier is a plain list of flat indices (no (row, col) tuples,
    no set/dict); distance is the layer counter, no dist array
  * S and E are found once per maze with bytes.find on the joined rows
  * input is read once (open(...,'rb').read()), output written once
  * input/output dirs honour MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR
    (the process driver stands the mounts in through these env vars);
    they fall back to /input and /output in the Docker sandbox
"""

import os

INPUT_DIR = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

WALL = 35  # ord('#')


def solve(r, c, rows):
    """Shortest S->E distance in one maze, or -1 if unreachable."""
    w = c + 2
    grid = bytearray(b"#" * w)
    for row in rows:
        grid += b"#" + row + b"#"
    grid += bytearray(b"#" * w)

    flat = b"".join(rows)
    s = flat.find(b"S")
    e = flat.find(b"E")
    si = (s // c + 1) * w + s % c + 1
    ei = (e // c + 1) * w + e % c + 1

    grid[si] = WALL
    frontier = [si]
    d = 0
    wall = WALL
    while frontier:
        d += 1
        nxt = []
        append = nxt.append
        for u in frontier:
            v = u - 1
            if grid[v] != wall:
                if v == ei:
                    return d
                grid[v] = wall
                append(v)
            v = u + 1
            if grid[v] != wall:
                if v == ei:
                    return d
                grid[v] = wall
                append(v)
            v = u - w
            if grid[v] != wall:
                if v == ei:
                    return d
                grid[v] = wall
                append(v)
            v = u + w
            if grid[v] != wall:
                if v == ei:
                    return d
                grid[v] = wall
                append(v)
        frontier = nxt
    return -1


def main():
    in_name = os.listdir(INPUT_DIR)[0]
    with open(os.path.join(INPUT_DIR, in_name), "rb") as f:
        data = f.read()
    lines = data.split(b"\n")
    t = int(lines[0])
    idx = 1
    answers = []
    for _ in range(t):
        header = lines[idx]
        idx += 1
        sp = header.find(b" ")
        r = int(header[:sp])
        c = int(header[sp + 1:])
        rows = lines[idx:idx + r]
        idx += r
        answers.append(str(solve(r, c, rows)))
    out_name = (in_name[:-3] + ".out" if in_name.endswith(".in")
                else in_name + ".out")
    with open(os.path.join(OUTPUT_DIR, out_name), "w") as f:
        f.write("\n".join(answers))
        f.write("\n")


if __name__ == "__main__":
    main()
