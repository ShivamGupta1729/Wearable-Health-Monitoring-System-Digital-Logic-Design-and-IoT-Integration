// Wearable Health Monitoring System - ESP32 (Arduino IDE / Wokwi), Group 4, DEC0101
// Simulated sensors: 3 potentiometers (pulse, SpO2, temperature) + slide switch (finger).
// Thresholds are DEMONSTRATION values, NOT clinical limits.
const int POT_PULSE = 34, POT_SPO2 = 35, POT_TEMP = 32;
const int PIN_FINGER = 5;
const int LED_WARN = 2, LED_FAULT = 4, BTN_ACK = 15;

bool Q = false;              // alert memory (Module 3)
int  countAlerts = 0;        // 2-bit counter, modulo 4 (Module 4)
bool S1 = false, S0 = false; // status register S1S0 = V A

void setup() {
  pinMode(LED_WARN, OUTPUT); pinMode(LED_FAULT, OUTPUT);
  pinMode(BTN_ACK, INPUT_PULLUP); pinMode(PIN_FINGER, INPUT_PULLUP);
  Serial.begin(115200);
}

void loop() {
  float pulse = 30 + analogRead(POT_PULSE) * (190.0 / 4095);  // 30..220 bpm
  float spo2  = 80 + analogRead(POT_SPO2)  * (20.0 / 4095);   // 80..100 %
  float temp  = 34 + analogRead(POT_TEMP)  * (11.0 / 4095);   // 34..45 C
  bool finger = (digitalRead(PIN_FINGER) == LOW);
  bool R = (digitalRead(BTN_ACK) == LOW);                     // acknowledge

  bool V  = finger && pulse >= 30 && pulse <= 220 && spo2 >= 70 && spo2 <= 100 && temp >= 30 && temp <= 45;
  bool H  = (pulse > 120 || pulse < 50);
  bool O  = (spo2 < 92);
  bool Tf = (temp > 38.0);

  bool A = V && (H || O || Tf);                // Module 1: A = V(H+O+T)
  bool F = !V;                                 // Module 1: F = NOT V
  int  code = O ? 2 : (H ? 1 : (Tf ? 3 : 0));  // Module 2: priority O>H>T
  bool E = A && !Q;                            // counter enable uses OLD Q
  Q = A || (Q && !R);                          // Module 3: Qnext = A + Q.R'
  if (E) countAlerts = (countAlerts + 1) % 4;  // Module 4: modulo-4 counter
  S1 = V; S0 = A;                              // Module 4: status register

  digitalWrite(LED_WARN, Q);
  digitalWrite(LED_FAULT, F);
  Serial.printf("pulse=%.0f spo2=%.1f temp=%.1f finger=%d | V=%d A=%d F=%d code=%d Q=%d count=%d S=%d%d\n",
                pulse, spo2, temp, finger, V, A, F, code, Q, countAlerts, S1, S0);
  delay(500);
}
