y,d,t = 2026, 1, "Dusty Shed"
part1, part2 = 1,1

# --------------------------------

dct = {}
with open(f"y{y}/d{d}/input.txt", "r", encoding="utf8") as f:
    for line in f:
       if int(line) in dct.keys(): dct[int(line)] += 1
       else: dct[int(line)] = 1

for _ in range(3):
    i = max(dct, key=dct.get)
    j = min(dct, key=dct.get)
    part1 *= i
    part2 *= j
    del dct[i]
    del dct[j]

# --------------------------------

print(f"\n\nAoC {y} | Day {d}: {t}")
print(f"Part 1: {part1}")
print(f"Part 2: {part2}")