import matplotlib.pyplot as plt
import numpy as np

w = 'X'
rules = {'X': 'F+[[X]-X]-F[-FX]+X', 'F': 'FF'}
angle = 25
length = 1
n = 6


def apply_rules(axiom):
    return ''.join([rules[c] if c in rules else c for c in axiom])


def generate_axiom():
    axiom = w
    for i in range(n):
        axiom = apply_rules(axiom)
    return axiom


def draw():
    axiom = generate_axiom()
    stack = []
    x, y = 0, 0
    positions = [(x, y)]
    cur_angle = 90
    for command in axiom:
        if command == 'F':
            x += length * np.cos(np.radians(cur_angle))
            y += length * np.sin(np.radians(cur_angle))
            positions.append((x, y))
        elif command == '+':
            cur_angle += angle
        elif command == '-':
            cur_angle -= angle
        elif command == '[':
            stack.append((x, y, cur_angle))
        elif command == ']':
            x, y, cur_angle = stack.pop()
            positions.append((x, y))

    return positions


plt.plot(*zip(*draw()), 'g-', lw=0.5)
plt.axis('equal')
plt.savefig('tree.png', dpi=300)
plt.show()
