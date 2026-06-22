import random
import rps2
import guess 
import sys
from enum import Enum
def game_arcade(name):
    while True:
        print("WELCOME TO ARCADE OF GAMES")
        game_choice=input(f"{name}, Enter \n 1.ROCK_PAPER_SCISSIR \n 2. GUESS GAME\n")
        if game_choice=="Q":
                sys.exit(f"{name} are leaving the game arcade")
        games=int(game_choice) 
        
        if games not in [1,2] and type(games) is not int:
            print(f"{name} please select the game to play or enter a valid input(number)")
            continue
       
           
        if games==1:
            rock_paper_scissor=rps2.Rps(name)
            rock_paper_scissor()
            
        else:
            guess.game_play(name)
              
if __name__=="__main__":
    import argparse
    arc=argparse.ArgumentParser(
        description="ARCADE OF ROCK_PAPER_SCOSSOR AND GUESS GAME" 
    )   
    arc.add_argument(
        "-n","--name", metavar="name",required=True, help="Arcade for two games ,credential are needed to start"
        
    ) 
    args=arc.parse_args()
    game_arcade(args.name)  
    
    
