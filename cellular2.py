#!/usr/bin/env python3
"""cellular2 - 2D cellular automaton with customizable rules (Life, Seeds, etc)."""
import sys

class CellularAutomaton:
    def __init__(self, width, height, rule="life"):
        self.w, self.h = width, height
        self.grid = [[0]*width for _ in range(height)]
        self.rules = {
            "life": (lambda n, alive: 1 if (alive and n in (2,3)) or (not alive and n == 3) else 0),
            "seeds": (lambda n, alive: 1 if not alive and n == 2 else 0),
            "highlife": (lambda n, alive: 1 if (alive and n in (2,3)) or (not alive and n in (3,6)) else 0),
        }
        self.rule = self.rules.get(rule, self.rules["life"])
    def set_cells(self, cells):
        for x, y in cells:
            if 0 <= x < self.w and 0 <= y < self.h:
                self.grid[y][x] = 1
    def step(self):
        new = [[0]*self.w for _ in range(self.h)]
        for y in range(self.h):
            for x in range(self.w):
                n = sum(self.grid[(y+dy)%self.h][(x+dx)%self.w]
                        for dy in (-1,0,1) for dx in (-1,0,1) if (dy,dx) != (0,0))
                new[y][x] = self.rule(n, self.grid[y][x])
        self.grid = new
    def population(self):
        return sum(sum(row) for row in self.grid)
    def render(self):
        return "\n".join("".join("#" if c else "." for c in row) for row in self.grid)

def test():
    ca = CellularAutomaton(5, 5, "life")
    # Blinker
    ca.set_cells([(1,2),(2,2),(3,2)])
    assert ca.population() == 3
    ca.step()
    assert ca.grid[1][2] == 1 and ca.grid[2][2] == 1 and ca.grid[3][2] == 1  # vertical
    assert ca.population() == 3
    ca.step()
    assert ca.grid[2][1] == 1 and ca.grid[2][2] == 1 and ca.grid[2][3] == 1  # horizontal again
    # Block (still life)
    ca2 = CellularAutomaton(4, 4, "life")
    ca2.set_cells([(1,1),(2,1),(1,2),(2,2)])
    ca2.step()
    assert ca2.population() == 4
    print("cellular2: all tests passed")

if __name__ == "__main__":
    test() if "--test" in sys.argv else print("Usage: cellular2.py --test")
