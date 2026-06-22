import sys
import  random
import math

def game_play(name):
    print("--------------------------------------------")
    print("STARTING GUESS GAME")
    print("--------------------------------------------")
    
    print(f"{name}, Please enter your favourite number ")
    player_number=int(input(f"{name} guess_number:"))
    computer_number=int(random.choice("123"))
    if player_number  not in [1,2,3] :
            return game_play()
    else:
          print(f"{name} your number:{player_number} \n computer_number: {computer_number},\n")  
    print("---------------------------------------")
    if player_number==computer_number:
           print(f"{name}your number: {player_number}\n computer_number: {computer_number},its a Tie game" )
    playagain=True
    while True:
        print(f"......{name}, !Please enter y for yes or q to quit...........")
        playagain=input(f"{name}, enter Y for yes or q to quit\n ")
        if playagain.lower() not in ["y","q"]:
           print("-------------PLEASE ENTER y OR q")
           continue
        else:
            break
    if playagain.lower()=="y":
        print(f"{name} YOU----PLAYAGAIN----------")
        return game_play(name)
    else:
        print("Thank you for playing")
        return
        

if __name__=="__main__":
    game_play()       
    