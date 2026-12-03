import hashlib

y,d,t = 2015, 4, "The Ideal Stocking Stuffer"
part1, part2 = 0, 0

# --------------------------------

s = "ckczppom"
hsh = hashlib.md5((s + str(part1)).encode())

while(hsh.hexdigest()[:5] != "00000"):
    part1 += 1
    hsh = hashlib.md5((s + str(part1)).encode())

part2 = part1
while(hsh.hexdigest()[:5] != "000000"):
    part2 += 1
    hsh = hashlib.md5((s + str(part2)).encode())
    print(hsh)

# --------------------------------

print(f"\n\nAoC {y} | Day {d}: {t}")
print(f"Part 1: {part1}")
print(f"Part 2: {part2}")