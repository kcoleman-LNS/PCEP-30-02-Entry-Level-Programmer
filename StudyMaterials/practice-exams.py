others = 0
for i in range(2):
    for j in range(2):
        if i != j:
            others += 1
else:
    others += 1
print(others)


angle = 0
for i in range(5):
    if i % 2 == 1:
        angle += 1
else:
    angle -= 1
print(angle)

answers = (True, True, False)
selection = answers[3:]
points = 0
for answer in selection[-2:]:
    if answer:
        points += 1
print(points)

def walk(stop, start = 1):
    print(start, end=' ')
    if start + 1 < stop:
        walk(stop, start + 1)

walk(3)