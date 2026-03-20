#include <Servo.h>

// Pin Definitions
const int trigPin = 10;
const int echoPin = 11;
const int servoPin = 12;

Servo myServo;

void setup() {
  pinMode(trigPin, OUTPUT);
  pinMode(echoPin, INPUT);
  Serial.begin(9600); // Standard baud rate for Uno
  myServo.attach(servoPin);
}

void loop() {
  // Sweep from 15 to 165 degrees
  for(int i=15; i<=165; i++){  
    myServo.write(i);
    delay(30); // Allow servo to reach position
    int distance = calculateDistance();
    
    // Send data in format: angle,distance.
    Serial.print(i);
    Serial.print(",");
    Serial.print(distance);
    Serial.print("."); // Using '.' as an end-of-packet marker
  }
  
  // Sweep back
  for(int i=165; i>15; i--){  
    myServo.write(i);
    delay(30);
    int distance = calculateDistance();
    Serial.print(i);
    Serial.print(",");
    Serial.print(distance);
    Serial.print(".");
  }
}

int calculateDistance(){ 
  digitalWrite(trigPin, LOW); 
  delayMicroseconds(2);
  digitalWrite(trigPin, HIGH); 
  delayMicroseconds(10);
  digitalWrite(trigPin, LOW);
  long duration = pulseIn(echoPin, HIGH);
  int distance = duration * 0.034 / 2;
  
  // Constrain distance to 40cm for better ML consistency
  if (distance > 40) distance = 40; 
  return distance;
}