import random
import sys
from enum import Enum
import math


def Rps(name=0):
    
    name
    player_wins=0
    computer_wins=0
    count=0
    loss_count=0
    Tie_count=0
    percentage_win=0
    percentage_loss=0
    percentage_draw=0
    def play_game():
        print("----------------------------")
        print("ROCK_PAPER_SCISSOR IS STARTING\n")
        print("---------------------------------")
        nonlocal percentage_win
        nonlocal percentage_loss
        nonlocal percentage_draw
        nonlocal player_wins
        nonlocal computer_wins
        nonlocal count
        nonlocal loss_count
        nonlocal Tie_count
        class RPS(Enum):
            ROCK=1
            PAPER=2
            SCISSOR=3
        
        player_choice=input("Enter \n 1.ROCK \n 2.PAPER \n 3.SCISSOR\n")
        player=int(player_choice)
        if player not in [1,2,3]:
           print("Please enter 1,2 or 3")
           print("........................................")
           return play_game()
        computer_choice=random.choice("123")
        computer=int(computer_choice)
        print(f"player has choose " + str(RPS(player)).replace("RPS.","")) 
        print(f"computer has choose " + str(RPS(computer)).replace("RPS.",""))
        def decider(player,computer,name):
            nonlocal percentage_win
            nonlocal percentage_loss
            nonlocal percentage_draw
            nonlocal player_wins
            nonlocal computer_wins
            nonlocal count
            nonlocal loss_count
            nonlocal Tie_count
            
            if player==1 and computer==3:
                player_wins+=1
                return(f"player wins")
            elif player==3 and computer==2:
                player_wins+=1
                return("player wins")
            elif player==2 and computer==1:
                player_wins+=1
                return("player wins")
            elif player==computer:
                Tie_count+=1
                return("Its a Tie game")
            else:
                loss_count+=1
                computer_wins+=1
                return("computer wins")
        count+=1    
        wins=decider(player,computer,name)
        print(wins)
        percentage_win=round((player_wins/count)*100,2)
        percentage_loss=round((loss_count/count)*100,2)
        percentage_draw=round(100-(percentage_win - percentage_loss),2)
        print(f"{name} have won {player_wins} game(s)  your percentage win is {percentage_win}")
        print(f"{name} have won {loss_count}  game(s) your percentage loss is {percentage_loss}")
        print(f"{name} drew {Tie_count} game(s)  your percentage win is {percentage_draw}")
        
           
        playagain=True
        print(f"{name}.......Play again............. ")
        while True:
            playagain=input(f"{name} please press y or q to quit\n")
            
            if playagain.lower() not in ["y","q"]:
                continue
            else:
                break
        if playagain.lower()=="y":
            return play_game()
        else:
            # percentage_win=round((player_wins/count)*100,2)
            # percentage_loss=round((loss_count/count)*100,2)
            # percentage_draw=round(100-(percentage_win - percentage_loss),2)
            # print(f"you have won {player_wins}  your percentage win is {percentage_win}")
            # print(f"you have won {loss_count}  your percentage loss is {percentage_loss}")
            # print(f"you drew {Tie_count}  your percentage win is {percentage_draw}")
            print("Thank you for playing.......Bye")
            return 
           
    return play_game
wins=Rps()


if __name__=="__main__":
    wins()
    
                  
        
                     
    
