#include<Servo.h>

// Output Pins

const int TriggerPin = 11;
const int EchoPin = 12;
const int motorSignalPin = 9;

// Starting Location

const int startAngle = 0;

// Rotation Limits

const int minimumAngle = 0;
const int maximumAngle = 175;

// speed

const int degreesPerCycle = 1;

// Library class instance

Servo motor;

void setup()

{

pinMode(TriggerPin, OUTPUT);
pinMode(EchoPin, INPUT);
motor.attach(motorSignalPin);
motor.write(startAngle);
delay(1000);                  // let the servo reach 0 before scanning
Serial.begin(9600);

}

void loop()
{

static int currentAngle = startAngle;
static int motorRotateAmount = degreesPerCycle;


// move motor

motor.write(currentAngle);
delay(10);

// Calculate the distance from the sensor, and write the value with location to serial

SerialOutput(currentAngle, CalculateDistance());

// update motor location
currentAngle += motorRotateAmount;

// if the motor has reached the limits, change direction

if(currentAngle <= minimumAngle || currentAngle >= maximumAngle)

{
  motorRotateAmount = -motorRotateAmount;

}

}

int CalculateDistance(void)

{

// Trigger the ultrasonic Sensor and record the time taken

digitalWrite(TriggerPin, HIGH);
delayMicroseconds(10);
digitalWrite(TriggerPin,LOW);
long duration = pulseIn(EchoPin, HIGH, 25000);    // give up after 25 ms (about 4.3 m), returns 0 if no echo

// convert duration to a distance
float distance = duration * 0.017F;
return int(distance);

}

void SerialOutput(const int angle, const int distance)

{

  // convert the angle and distance to a string and serial print
  Serial.println(String(angle) + "," + String(distance));


}