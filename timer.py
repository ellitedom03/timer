#!/usr/bin/env python3
"""Timer — Countdown timer and stopwatch. HamdenTwins Digital. MIT. v1.0.0"""
import sys, time, argparse, threading
V="1.0.0"

def countdown(secs):
    while secs >= 0:
        m, s = divmod(secs, 60)
        print(f"\r  ⏱  {m:02d}:{s:02d}", end="", flush=True)
        if secs == 0: print("\n  Done!"); break
        time.sleep(1); secs -= 1

def stopwatch():
    start = time.time()
    try:
        while True:
            elapsed = int(time.time() - start)
            m, s = divmod(elapsed, 60); h, m = divmod(m, 60)
            print(f"\r  ⏱  {h:02d}:{m:02d}:{s:02d}", end="", flush=True)
            time.sleep(0.1)
    except KeyboardInterrupt:
        print(f"\n  Stopped at {h:02d}:{m:02d}:{s:02d}")

def pomodoro():
    for i in range(4):
        print(f"\n  🍅 Pomodoro {i+1}/4 — Focus!")
        countdown(25*60)
        if i < 3: print("  ☕ 5 min break"); countdown(5*60)
    print("\n  🎉 4 pomodoros complete! Long break time.")

def main():
    p = argparse.ArgumentParser(description=f"Timer v{V}")
    s = p.add_subparsers(dest="cmd")
    s.add_parser("pomodoro")
    sw = s.add_parser("stopwatch")
    cd = s.add_parser("countdown"); cd.add_argument("time",help="Time (e.g., 5m, 30s, 1h)")
    a = p.parse_args()
    if a.cmd == "pomodoro": pomodoro()
    elif a.cmd == "stopwatch": stopwatch()
    elif a.cmd == "countdown":
        t = a.time; secs = int(t[:-1]) * {"s":1,"m":60,"h":3600}.get(t[-1],60)
        countdown(secs)
    else: p.print_help()
if __name__=="__main__": main()
