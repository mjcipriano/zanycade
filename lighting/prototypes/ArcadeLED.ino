int LED_green_1 = 2;
int LED_blue_1 = 3;
int BUTTON_green_1 = 22;
int BUTTON_blue_1 = 23;
int lastval = 0;
int pulseDir = 1;

char receivedChar;
boolean newData = false;

void setup() {
  // put your setup code here, to run once:
  pinMode(LED_green_1,OUTPUT);
  pinMode(LED_blue_1,OUTPUT);
  pinMode(BUTTON_green_1, INPUT_PULLUP);
  pinMode(BUTTON_blue_1, INPUT_PULLUP);
  Serial.begin(250000);
}

void loop() {
  // put your main code here, to run repeatedly:

 lastval = lastval + pulseDir;
 if(lastval > 150)
 {
  pulseDir = -1;
 }
 if(lastval <= 0)
 {
  pulseDir = 1;
 }
  analogWrite(LED_green_1,lastval);
  analogWrite(LED_blue_1,lastval);

  
  delay(1);

  Serial.print("Blue:");
  Serial.print(digitalRead(BUTTON_blue_1));
  Serial.print(" Green:");
  Serial.print(digitalRead(BUTTON_green_1));
  Serial.print  (" LED:");
  Serial.print(lastval);
  Serial.print(" DIR:");
  Serial.print(pulseDir);
  Serial.print("\n");
  recvOneChar();
  if(newData)
  {
    showNewData();
    delay(500);
  }
  
}

void recvOneChar() {
 if (Serial.available() > 0) {
 receivedChar = Serial.read();
 newData = true;
 }
}

void showNewData() {
 if (newData == true) {
 Serial.print("This just in ... ");
 Serial.println(receivedChar);
 newData = false;
 }
}
