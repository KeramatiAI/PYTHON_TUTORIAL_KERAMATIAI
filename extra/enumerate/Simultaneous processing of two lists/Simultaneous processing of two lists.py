names = ["Ali", "Sara", "Reza"]
scores = [85, 92, 78]

for i, (name, score) in enumerate(zip(names, scores), start=1):
    print(f"{i}) {name}: {score}")

"""
output:

1) Ali: 85
2) Sara: 92
3) Reza: 78
"""