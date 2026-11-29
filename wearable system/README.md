**Wearable Health Monitoring System - Digital Logic + IoT Simulation**

DEC0101 | Group 4 | B.Tech CSE (Data Science)

Educational simulation with synthetic inputs and demonstration thresholds. Not a medical device. No physical hardware was built.

**Files (all in the same folder)**

- [logic.py](http://logic.py) - model of Modules 1-4: A = V(H+O+T), F = NOT V, priority O>H>T, alert memory Q, episode counter, status register
- test_logic.py - 240 checks (Modules 1-2) and 96 combinations (Modules 3-4)
- [simulate.py](http://simulate.py) - 12-step demo in the terminal; python simulate.py -i for your own values
- index.html - visual simulator (double-click to open in a browser)
- wearable_health_monitor.ino - ESP32 / Arduino firmware (Module 5)

**Run**

```
python test_logic.py
python simulate.py
python simulate.py -i
```

Then double-click index.html.