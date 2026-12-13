#include <Arduino.h>
// #include <Throttle.h>
#include <Throttle.h>

#define LED_green_PIN 2
#define LED_blue_PIN 3
#define LED_four_PIN 4
#define BUTTON_green_PIN 22
#define BUTTON_blue_PIN 23
#define BUTTON_four_PIN 24

#define Throttle_INTERVAL 25

int lastval = 0;
int pulseDir = 1;
int dataSet = 0;

char receivedChar;
String inString = "";

boolean newData = false;

Throttle GREEN_button = Throttle(); // Instantiate a Throttle object
Throttle BLUE_button = Throttle(); // Instantiate a Throttle object
Throttle FOUR_button = Throttle(); // Instantiate a Throttle object

void setup() {
  // put your setup code here, to run once:
  pinMode(LED_green_PIN,OUTPUT);
  pinMode(LED_blue_PIN,OUTPUT);
  pinMode(LED_four_PIN,OUTPUT);

  //pinMode(BUTTON_green_PIN, INPUT_PULLUP);
  //pinMode(BUTTON_blue_PIN, INPUT_PULLUP);
  GREEN_button.attach(BUTTON_green_PIN,INPUT_PULLUP); // Attach the deThrottler to a pin with INPUT_PULLUP mode
  BLUE_button.attach(BUTTON_blue_PIN,INPUT_PULLUP); // Attach the deThrottler to a pin with INPUT_PULLUP mode
  FOUR_button.attach(BUTTON_four_PIN,INPUT_PULLUP); // Attach the deThrottler to a pin with INPUT_PULLUP mode
  
  GREEN_button.interval(Throttle_INTERVAL); 
  BLUE_button.interval(Throttle_INTERVAL); 
  FOUR_button.interval(Throttle_INTERVAL); 

  
  Serial.begin(250000);
}

void loop() {

  updateSensors();


  if(lastval > 254)
  {
    lastval = 254;
  } else if (lastval < 0)
  {
     lastval = 0;
  }
  if(BLUE_button.fell())
  {
    lastval = lastval - 1;
  }
  
  if(GREEN_button.fell())
  {
    lastval = lastval + 1;
  }
  
  analogWrite(LED_green_PIN,lastval);
  analogWrite(LED_blue_PIN,lastval);
  analogWrite(LED_four_PIN,lastval);

  Serial.print("Blue:");
  Serial.print(BLUE_button.read());
  Serial.print(" Green:");
  Serial.print(GREEN_button.read());
  Serial.print(" Four:");
  Serial.print(FOUR_button.read());
  Serial.print  (" LED:");
  Serial.print(lastval);
  Serial.print(" DIR:");
  Serial.print(pulseDir);
  Serial.print("\n");
  
}

void recvOneChar() {
 if (Serial.available() > 0) {
 receivedChar = Serial.read();
 inString += (char)receivedChar;
 newData = true;
 }
}

void showNewData() {
 if (newData == true) {
 Serial.print("This just in ... ");
 Serial.println(inString);
 inString = "";
 newData = false;
 }
}

void updateSensors() {

  recvOneChar();
  if(newData)
  {
    dataSet = inString.toInt() * 28;
    lastval = dataSet;
    showNewData();
    delay(500);
  }
   
  GREEN_button.update();
  BLUE_button.update();
  FOUR_button.update();
}
