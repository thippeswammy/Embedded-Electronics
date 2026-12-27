const int trigPin1 = 0+2;
const int echoPin1 = 1+2;
const int trigPin2 = 2+2;
const int echoPin2 = 3+2;
const int light = 4+2;

int distance=40;
int numberOfAnimal=0;
// defines variables
long duration;
int distance1;
int distance2;
void setup() {
  pinMode(trigPin1, OUTPUT); // Sets the trigPin as an Output
  pinMode(echoPin1, INPUT); // Sets the echoPin as an Input
  
  pinMode(trigPin2, OUTPUT); // Sets the trigPin as an Output
  pinMode(echoPin2, INPUT); // Sets the echoPin as an Input

  pinMode(light,OUTPUT);
  Serial.begin(9600); // Starts the serial communication
}

bool Ultr1(){
  digitalWrite(trigPin1, LOW);
  delayMicroseconds(2);
  // Sets the trigPin on HIGH state for 10 micro seconds
  digitalWrite(trigPin1, HIGH);
  delayMicroseconds(10);
  digitalWrite(trigPin1, LOW);
  // Reads the echoPin, returns the sound wave travel time in microseconds
  duration = pulseIn(echoPin1, HIGH);
  // Calculating the distance
  distance1 = duration * 0.034 / 2;
  if(distance1<distance){
    return true;
  }else{
    return false;
  }
}

bool Ultr2(){
  digitalWrite(trigPin2, LOW);
  delayMicroseconds(2);
  // Sets the trigPin on HIGH state for 10 micro seconds
  digitalWrite(trigPin2, HIGH);
  delayMicroseconds(10);
  digitalWrite(trigPin2, LOW);
  // Reads the echoPin, returns the sound wave travel time in microseconds
  duration = pulseIn(echoPin2, HIGH);
  // Calculating the distance
  distance2 = duration * 0.034 / 2;
  if(distance2<distance){
    return true;
  }else{
    return false;
  }
}

bool a=false,c=false;
int first=0;
void loop() {
  // Clears the trigPin
  bool u1,u2;
  u1=Ultr1();
  u2=Ultr2();

  if(u1&&first==0){
    first=1;
  }
  if(u2&&first==0){
    first=2;
  }

  if(u1) a=true;
  if(u2) c=true;
  
  if(!u2&&a) c=false;
  if(!u1&&c) a=false;
  
  if(!u1&&!u2){
    if(first==1&&c){
      numberOfAnimal=numberOfAnimal+1;
    }
    if(first==2&&a&&numberOfAnimal>=1){
      numberOfAnimal=numberOfAnimal-1;
    }
    first=0;
    a=false;
    c=false;
  }

  if(numberOfAnimal!=0||u1||u2){
    digitalWrite(light, HIGH);
    Serial.print("   ON   numberOfAnimal = ");
    Serial.print(numberOfAnimal);
  }else{
    digitalWrite(light, LOW);
    Serial.print("  OFF   numberOfAnimal = ");
    Serial.print(numberOfAnimal);
  }
  
  Serial.print("   FIRST = ");
  Serial.print(first);
  if(numberOfAnimal!=0){
   Serial.println("   INSIDE"); 
  }else{
   Serial.println("   OUTSIDE");
  }
  
}