#include <Servo.h>

Servo myServo;

const int servoPin = 3;
const int triggerPin = 7;  // pin connected to Jetson GPIO

int lastState = LOW;

void setup() {
  myServo.attach(servoPin);
  pinMode(triggerPin, INPUT);

  // Optional: start servo at 0 position
  myServo.write(0);
}

void loop() {
  int currentState = digitalRead(triggerPin);

  // Detect rising edge (LOW → HIGH)
  if (currentState == HIGH && lastState == LOW) {
    runServo();
  }

  lastState = currentState;
}

void runServo() {
  // Move 0 → 180
  for (int pos = 0; pos <= 180; pos++) {
    myServo.write(pos);
    delay(10);
  }

  delay(300); // small pause at top

  // Move 180 → 0
  for (int pos = 180; pos >= 0; pos--) {
    myServo.write(pos);
    delay(10);
  }

  delay(300); // small pause at bottom
}
