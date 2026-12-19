"""Lighthouse Storm Rescue Simulator

Guide ships safely to harbour during storms by timing the lighthouse beam and rescue boats.
Stdlib only. Run directly for a seeded autoplay demo.
"""
import math, random
from dataclasses import dataclass, field


@dataclass
class Body:
    x: float = 0.0; y: float = 0.0
    vx: float = 14.0; vy: float = 9.0
    fuel: float = 100.0
    path: list = field(default_factory=list)

G = 9.8
TARGET = (120.0, 18.0)

def gravity_at(x, y):
    # Pull toward a gravity well / opposing force that weakens with distance.
    dx, dy = 60.0 - x, 35.0 - y
    dist2 = max(120.0, dx * dx + dy * dy)
    strength = 2600.0 / dist2
    return dx / math.sqrt(dist2) * strength, dy / math.sqrt(dist2) * strength - G * 0.18

def step(b, dt, thrust):
    gx, gy = gravity_at(b.x, b.y)
    if thrust and b.fuel > 0:
        b.vx += thrust[0] * dt; b.vy += thrust[1] * dt
        b.fuel = max(0.0, b.fuel - dt * 6)
    b.vx += gx * dt; b.vy += gy * dt
    b.x += b.vx * dt; b.y += b.vy * dt
    b.path.append((b.x, b.y))

def distance_to_target(b):
    return math.hypot(TARGET[0] - b.x, TARGET[1] - b.y)

def autopilot(b):
    """Small thrust corrections toward the safe harbour."""
    dx, dy = TARGET[0] - b.x, TARGET[1] - b.y
    return (max(-3, min(3, dx * 0.04)), max(-3, min(3, dy * 0.05 + 1.2)))

def render(b):
    rows, cols = 10, 48
    grid = [[" "] * cols for _ in range(rows)]
    tx = min(cols - 1, int(TARGET[0] / 140 * cols)); ty = max(0, rows - 1 - int(TARGET[1] / 60 * rows))
    grid[ty][tx] = "◎"
    for x, y in b.path[::4]:
        cx, cy = int(x / 140 * cols), rows - 1 - int(y / 60 * rows)
        if 0 <= cx < cols and 0 <= cy < rows: grid[cy][cx] = "."
    cx, cy = int(b.x / 140 * cols), rows - 1 - int(b.y / 60 * rows)
    if 0 <= cx < cols and 0 <= cy < rows: grid[cy][cx] = "◆"
    print("\n".join("".join(r) for r in grid))

def main():
    b = Body(); dt = 0.25
    print("Lighthouse Storm Rescue Simulator - autoplay demo")
    print("Simulating rescue boat under storm wind toward the safe harbour...\n")
    for tick in range(80):
        step(b, dt, autopilot(b) if tick % 3 == 0 else None)
        if tick % 10 == 0:
            print(f"t={tick*dt:5.1f}s pos=({b.x:6.1f}, {b.y:5.1f}) "
                  f"speed={math.hypot(b.vx,b.vy):5.1f} fuel={b.fuel:5.1f} "
                  f"distance={distance_to_target(b):6.1f}")
        if distance_to_target(b) < 6:
            print(f"\nReached the safe harbour at t={tick*dt:.1f}s with {b.fuel:.0f} fuel left!")
            break
        if b.y < -5:
            print("\nThe rescue boat fell short. Adjust launch angle and retry."); break
    else:
        print(f"\nClosest approach ended {distance_to_target(b):.1f} units from target.")
    render(b)
    peak = max(y for _, y in b.path)
    print(f"Peak height {peak:.1f}, path points {len(b.path)}")


STRATEGY_TIPS = [
    "Watch the trend, not just one round: patterns beat luck.",
    "Keep a reserve for emergencies instead of spending everything.",
    "Upgrade early when you can afford it; small gains compound.",
    "When pressure rises, protect safety before chasing score.",
    "Review the final report and change one decision next run.",
]

def difficulty_curve(rounds=10):
    """Return a simple rising difficulty curve for planning."""
    curve = []
    for r in range(1, rounds + 1):
        curve.append(round(1.0 + 0.18 * r + 0.012 * r * r, 2))
    return curve

def print_strategy_tips():
    print("\nStrategy tips:")
    for i, tip in enumerate(STRATEGY_TIPS, 1):
        print(f"  {i}. {tip}")
    print("Difficulty curve:", difficulty_curve())

if __name__ == "__main__":
    main()
    print_strategy_tips()
