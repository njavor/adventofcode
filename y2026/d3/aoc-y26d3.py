y,d,t = 2026, 3, "Foggy Forest"
part1, part2 = 0, 0

# --------------------------------

with open(f"y{y}/d{d}/input.txt", "r", encoding="utf8") as f: mtrx = f.read().splitlines()

def searchSquare(i, j, mtrx):
    res = 0
    ii, jj = i+1, j+1
    while ii < len(mtrx):
        if jj < len(mtrx[0]):
            if mtrx[ii][jj] == "#" and mtrx[i][jj] == "#" and mtrx[ii][j] == "#": res += 1
            jj += 1
        ii += 1
    return res

for i in range(len(mtrx)):
    for j in range(len(mtrx[0])):
        if(mtrx[i][j] == "#"): part1 += searchSquare(i, j, mtrx)

# --------------------------------

print(f"\n\nAoC {y} | Day {d}: {t}")
print(f"Part 1: {part1}")
print(f"Part 2: {part2}")