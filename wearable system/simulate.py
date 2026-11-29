"""Terminal simulation.
  python simulate.py       -> 12-step demo scenario (also saves demo_results.csv)
  python simulate.py -i    -> type your own values, one clock edge per line
"""
import csv, sys
from logic import Monitor

SCENARIO = [  # name, pulse, spo2, temp, finger, ack
    ("Normal", 78, 98, 36.8, 1, 0), ("Normal", 82, 97, 36.9, 1, 0),
    ("High pulse", 135, 97, 36.9, 1, 0), ("Pulse normal", 85, 97, 36.9, 1, 0),
    ("Acknowledge", 85, 97, 36.9, 1, 1), ("Low SpO2", 90, 89, 36.9, 1, 0),
    ("Fever", 90, 96, 38.6, 1, 0), ("Acknowledge", 90, 96, 37.0, 1, 1),
    ("Finger removed", 0, 0, 36.8, 0, 0), ("Finger back", 76, 98, 36.7, 1, 0),
    ("All flags", 140, 88, 38.5, 1, 0), ("Acknowledge", 80, 97, 36.8, 1, 1)]
HDR = ["step", "scenario", "pulse", "spo2", "temp", "V", "H", "O", "T", "A", "F", "code", "Q", "count", "S1S0"]
NAMES = {0: "none", 1: "pulse", 2: "oxygen", 3: "temp"}


def show(row):
    print(f"{row[0]:>4} {row[1]:<15}{row[2]:>6}{row[3]:>6}{row[4]:>6}  V={row[5]} H={row[6]} O={row[7]} T={row[8]}"
          f"  A={row[9]} F={row[10]} code={NAMES[row[11]]:<6} Q={row[12]} count={row[13]} S={row[14]}"
          + ("   <== WARNING LED ON" if row[12] else "") + ("   <== FAULT LED ON" if row[10] else ""))


def demo():
    m, rows = Monitor(), []
    for i, (n, p, s, t, f, a) in enumerate(SCENARIO, 1):
        o = m.step(p, s, t, f, a)
        row = [i, n, p, s, t, o["V"], o["H"], o["O"], o["T"], o["A"], o["F"], o["code"], o["Q"], o["count"], o["S"]]
        rows.append(row); show(row)
    with open("demo_results.csv", "w", newline="") as fh:
        csv.writer(fh).writerows([HDR] + rows)
    print("\nSaved demo_results.csv")


def interactive():
    m, i = Monitor(), 0
    print("Type: pulse spo2 temp finger(0/1) ack(0/1)   e.g.  135 97 36.9 1 0     (q = quit)")
    while True:
        line = input("> ").strip()
        if line.lower() == "q":
            break
        try:
            p, s, t, f, a = line.split()
            o = m.step(float(p), float(s), float(t), int(f), int(a))
        except ValueError:
            print("Bad input - need 5 numbers"); continue
        i += 1
        show([i, "manual", p, s, t, o["V"], o["H"], o["O"], o["T"], o["A"], o["F"], o["code"], o["Q"], o["count"], o["S"]])


if __name__ == "__main__":
    interactive() if "-i" in sys.argv else demo()
