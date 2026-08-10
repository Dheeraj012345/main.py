#                               the length of code is 100 line 
#                           that code has 3 part in the 100 line of code 

#                               created  ROCK , PAPER ,SCISSERS
# condition
#  1=input
# 2= computer chose
# 3= winer 


#                         my first day  code without any  knowelege about the this code/game
                            #    in this code input is num
# 1=="rock"
# 2=="paper"
# 3=="scissors"
# print(1)
# user1=input("user 1 input:")
# user2=input("user 2 input:")
# if (user1==user2):
#     print("draw the game")
# elif(user1>user2):
#     print("user one is winer ")
# else:
#     print("user 2 is winer")


#                                    same code with the little bit help of Ai 
                                        #  input is rock paper scissors


# p1=input("palyer 1 (rock /peper/scissors)").lower()
# p2=input("palyer 2 (rock /peper/scissors)").lower()
# if p1==p2:
#     print("draw match")
# elif(p1=="rock" and p2=="paper") or (p1=="paper" and p2=="rock"):
#     print("paper win")
# elif(p1=="rock" and p2=="scissors") or (p1=="scissors" and p2=="rock"):
#     print("rock win")

# elif(p1=="paper" and p2=="scissors") or (p1=="scissors" and p2=="paper"):
#     print("scissors win")
# else:
#     print("wrong input only rock /paper /scissors ")


#                                                      // that is a my final code//
  
                                                    #    input is rock paper scissors



import time
import os
while True:
 rock=1
 paper=2
 secioer=3
 print("="*20,"chose any one ", "="*20)
 print("1 == rock")
 print("2 == peper")
 print("3 == secioer")

 user1=input("player 1(rock/paper/scissors):").lower()
 user2=input("player 2(rock/paper/scissors):").lower()

 print("rock paper scissors")
 os.system('powershell -Command "Add-Type -AssemblyName System.Speech; $speak = New-Object System.Speech.Synthesis.SpeechSynthesizer; $speak.Speak(\'rock paper scissors \')"')


 if (user1==user2):
  print("draw amtch")
  os.system('powershell -Command "Add-Type -AssemblyName System.Speech; $speak = New-Object System.Speech.Synthesis.SpeechSynthesizer; $speak.Speak(\'match draw ho gaya \')"')


 elif(user1=="paper" and user2=="scissors"):
   print("player two is winer ")
   os.system('powershell -Command "Add-Type -AssemblyName System.Speech; $speak = New-Object System.Speech.Synthesis.SpeechSynthesizer; $speak.Speak(\'pyalyer two is winer \')"')
 elif(user1=="scissors" and user2=="paper"):
  print("player one is winer ")
  os.system('powershell -Command "Add-Type -AssemblyName System.Speech; $speak = New-Object System.Speech.Synthesis.SpeechSynthesizer; $speak.Speak(\'player one is winer \')"')


 elif(user1=="paper" and user2=="rock"):
  print("player one is winer ")
  os.system('powershell -Command "Add-Type -AssemblyName System.Speech; $speak = New-Object System.Speech.Synthesis.SpeechSynthesizer; $speak.Speak(\'player one is winer \')"')
 elif(user1=="rock" and user2=="paper"):
   print("player two is winer ")
   os.system('powershell -Command "Add-Type -AssemblyName System.Speech; $speak = New-Object System.Speech.Synthesis.SpeechSynthesizer; $speak.Speak(\'player two is winer \')"')

 elif(user1=="scissors" and user2=="rock"):
  print("player tow is winer ")
  os.system('powershell -Command "Add-Type -AssemblyName System.Speech; $speak = New-Object System.Speech.Synthesis.SpeechSynthesizer; $speak.Speak(\'player two is winer \')"')
 elif(user1=="rock" and user2=="scissors"):
  print("player one is winer ")
  os.system('powershell -Command "Add-Type -AssemblyName System.Speech; $speak = New-Object System.Speech.Synthesis.SpeechSynthesizer; $speak.Speak(\'player one is winer\')"')

 else:
  print("invaild input chose only (rock/paper/scissors)")
  os.system('powershell -Command "Add-Type -AssemblyName System.Speech; $speak = New-Object System.Speech.Synthesis.SpeechSynthesizer; $speak.Speak(\'saho option dalo\')"')
  time.sleep(2)








