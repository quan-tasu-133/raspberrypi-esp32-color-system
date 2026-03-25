#include <Arduino.h>
#include <Wire.h>
#include <LiquidCrystal_I2C.h>
#include "Audio.h"
#include "FS.h"
#include "SD_MMC.h"

// LCD
#define SDA_PIN 21
#define SCL_PIN 22

// SD card (SD_MMC)
#define SD_MMC_CMD 15
#define SD_MMC_CLK 14
#define SD_MMC_D0  2

// I2S audio
#define I2S_BCLK 26
#define I2S_LRC  25
#define I2S_DOUT 27

// Motor
#define MOTOR_LEFT 18
#define MOTOR_RIGHT 19

LiquidCrystal_I2C lcd(0x27,16,2);
Audio audio;

void setup() {

  Serial.begin(115200);

  // Motor
  pinMode(MOTOR_LEFT, OUTPUT);
  pinMode(MOTOR_RIGHT, OUTPUT);

  // LCD
  Wire.begin(SDA_PIN,SCL_PIN);
  lcd.init();
  lcd.backlight();
  lcd.print("SYSTEM READY");

  // SD card
  SD_MMC.setPins(SD_MMC_CLK, SD_MMC_CMD, SD_MMC_D0);

  if(!SD_MMC.begin("/sdcard", true)){
    Serial.println("SD Card Mount Failed");
  } else {
    Serial.println("SD Card OK");
  }

  // Audio
  audio.setPinout(I2S_BCLK, I2S_LRC, I2S_DOUT);
  audio.setVolume(12);
}

void loop() {

  audio.loop();

  if(Serial.available()){

    char cmd = Serial.read();

    switch(cmd){

      case 'B':
        digitalWrite(MOTOR_LEFT,HIGH);
        digitalWrite(MOTOR_RIGHT,HIGH);
        Serial.println("Motor RUN");
      break;

      case 'R':
        digitalWrite(MOTOR_LEFT,LOW);
        digitalWrite(MOTOR_RIGHT,LOW);
        Serial.println("Motor STOP");
      break;

      case 'Y':
        Serial.println("Play Music");
        audio.stopSong();
        audio.connecttoFS(SD_MMC,"/music/rbc.mp3");
      break;

      case 'P':
        lcd.clear();
        lcd.setCursor(0,0);
        lcd.print("HAPPY BIRTHDAY");
        lcd.setCursor(3,1);
        lcd.print("TO YOU!!");
      break;

    }
  }
}

void audio_info(const char *info){
  Serial.println(info);
}
