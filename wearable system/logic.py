"""Wearable Health Monitoring System - digital logic model (Group 4, DEC0101).
Thresholds are DEMONSTRATION values, not clinical limits. Inputs are synthetic."""

PULSE_HIGH, PULSE_LOW = 120, 50      # bpm
SPO2_LOW = 92                        # percent
TEMP_HIGH = 38.0                     # degree C


def validity(pulse, spo2, temp, finger):
    """V = 1 only if a finger is present and readings are plausible."""
    return int(bool(finger) and 30 <= pulse <= 220 and 70 <= spo2 <= 100 and 30 <= temp <= 45)


def flags(pulse, spo2, temp):
    """Flags H (pulse), O (oxygen), T (temperature)."""
    H = int(pulse > PULSE_HIGH or pulse < PULSE_LOW)
    O = int(spo2 < SPO2_LOW)
    T = int(temp > TEMP_HIGH)
    return H, O, T


def warning(V, H, O, T):
    """Module 1: A = V(H + O + T)."""
    return int(V and (H or O or T))


def fault(V):
    """Module 1: F = NOT V."""
    return int(not V)


def priority_code(H, O, T):
    """Module 2: priority encoder O > H > T. C1 = O + T.H', C0 = O'(H + T)."""
    c1 = int(O or (T and not H))
    c0 = int((not O) and (H or T))
    return 2 * c1 + c0          # 2 = oxygen, 1 = pulse, 3 = temperature, 0 = none


def decoder(code, V):
    """Module 2: 2-to-4 decoder with enable V (one-hot)."""
    return [int(V and code == i) for i in range(4)]


def mux4(select, d):
    """Module 2: 4-to-1 multiplexer."""
    return d[select]


def add3(a, b):
    """Module 2: 3-bit ripple-carry adder. Returns (sum, carry_out)."""
    carry, out = 0, 0
    for i in range(3):
        x, y = (a >> i) & 1, (b >> i) & 1
        out |= (x ^ y ^ carry) << i
        carry = (x & y) | (carry & (x ^ y))
    return out, carry


def sub3(a, b):
    """Module 2: subtraction by two's complement, modulo 8."""
    return (a + ((~b) & 7) + 1) & 7


class Monitor:
    """Modules 3-4: alert memory Q, 2-bit episode counter, 2-bit status register."""

    def __init__(self):
        self.q, self.count, self.s1, self.s0 = 0, 0, 0, 0

    def reset(self):                       # Z = 1
        self.q, self.count, self.s1, self.s0 = 0, 0, 0, 0

    def step(self, pulse, spo2, temp, finger, ack=0, reset=0):
        """One rising clock edge. All registers use the OLD state."""
        V = validity(pulse, spo2, temp, finger)
        H, O, T = flags(pulse, spo2, temp)
        A = warning(V, H, O, T)
        F = fault(V)
        code = priority_code(H, O, T)
        E = int(A and not self.q)          # counter enable uses old Q
        if reset:
            self.reset()
        else:
            self.q = int(A or (self.q and not ack))     # Q_next = A + Q.R'
            self.count = (self.count + E) % 4           # modulo-4 counter
            self.s1, self.s0 = V, A                     # status register S1S0 = V A
        return dict(V=V, H=H, O=O, T=T, A=A, F=F, code=code, Q=self.q,
                    count=self.count, S=f"{self.s1}{self.s0}")
