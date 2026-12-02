y,d,t = 2026, 2, "Fulminating Farmland"
part1, part2 = 0, 0

# --------------------------------

def distance(program):
    res = 0
    waypoints, cpos = "roygbv", 'r'
    for c in program:
        dist = waypoints.index(c) - waypoints.index(cpos)
        res += dist
        if dist <= 0: res += 6
        cpos = c
    return res

s = ""
with open(f"y{y}/d{d}/input.txt", "r", encoding="utf8") as f:
    for line in f: s += line
s2 = "r"*s.count('r')+"v"*s.count('v')+"b"*s.count('b')+"g"*s.count('g')+"y"*s.count('y')+"o"*s.count('o')

part1 = distance(s)
part2 = distance(s2)

# --------------------------------

print(f"\n\nAoC {y} | Day {d}: {t}")
print(f"Part 1: {part1}")
print(f"Part 2: {part2}")