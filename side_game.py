import random
import time
class TicTacToe:
   def __init__(self,vs_ai=False,ai_player="O"):
     self.board= [" " for _ in range(9)]
     self.current_player="X"
     self.vs_ai=vs_ai
     self.ai_player=ai_player
    
   def print_board(self):
       print()
       for i in range(0,9,3):
          print(f"| {self.board[i]} | {self.board[i+1]} | {self.board[i+2]} |")
       print()
    
   def make_move(self,position):
       if self.board[position] == " ":
          self.board[position] = self.current_player
          return True
       return False
   
   def get_ai_move(self):
      win_combos = [ [0,1,2], [3,4,5], [6,7,8],
                     [0,3,6], [1,4,7], [2,5,8],
                     [0,4,8], [2,4,6] ]
      
      #Try to win
      for combo in win_combos:
         spots=[]
         for i in combo:
            spots.append(self.board[i])
         if spots.count(self.ai_player) == 2 and spots.count(" ") == 1:
            return combo[spots.index(" ")]
      
      #Try to block opponent
      opponent="X" if self.ai_player=="O" else "O"
      for combo in win_combos:
         spots=[]
         for i in combo:
            spots.append(self.board[i])
         if spots.count(opponent) == 2 and spots.count(" ") == 1:
            return combo[spots.index(" ")]
      
      #Take center if available
      if self.board[4] == " ":
         return 4
      
      #Take corners if available
      corners=[0,2,6,8]
      corner=[]
      for i in corners:
         if self.board[i] == " ":
            corner.append(i)
      if corner:
         return random.choice(corner)
      
      #Take sides if available
      sides=[1,3,5,7]
      side=[]
      for i in sides:
            if self.board[i] == " ":
                side.append(i)
      if side:
            return random.choice(side)
      
    
   def switch_player(self):
       self.current_player="O" if self.current_player=="X" else "X"
    
   def check_winner(self):
      wins=[
          (0,1,2), (3,4,5), (6,7,8),
          (0,3,6), (1,4,7), (2,5,8),
          (0,4,8), (2,4,6)
        ]
      for a,b,c in wins:
         if self.board[a] == self.board[b] == self.board[c] !=" ":
            return self.board[a]
         
      if " " not in self.board:
         return "Draw"
      return None
   
   def play(self):
      while True:
         self.print_board()

         if self.vs_ai and self.current_player == self.ai_player:
            time.sleep(0.3)
            move=self.get_ai_move()
            print(f"AI {self.ai_player} choses {move}")
         
         else:
            move=input(f"Player {self.current_player} choose (1-9): ")
            if not move.isdigit() or not(1<= int(move) <=9):
               print("Invalid input, try again")
               continue
            
            move=int(move) - 1
         
         if not self.make_move(move):
            print("Spot already taken, try another spot.")
            continue

         winner=self.check_winner()
         if winner:
            if winner == "Draw":
               print("The game ended in draw, kudos to both players for going tic for tac!.")
               self.print_board()
            else:
               print(f"Player {winner} wins!")
               self.print_board()
            
            play_again=input("Do you want to play again? (y/n): ").lower()
            if play_again in ("yes","y"):
               self.board=[" " for _ in range (9)]
               self.current_player="X"
               continue
            else:
               print("Thanks for playing tic tac toe. Returning to main menu", end="",flush=True)
               for _ in range(3):
                  time.sleep(0.5)
                  print(".", end="", flush=True)
               print
               break
         
         self.switch_player()
    

def main():
   menu()

def menu():
   while True:
      print("============================== OPPONENT OPTIONS ============================")
      print("1. Play against AI")
      print("2. Play with your friend")
      print("3. Exit")

      try:
         choose=int(input("Choose opponent: "))
      except ValueError:
         print("Invalid input, try again")
      
      match choose:
         case 1:
            TicTacToe(vs_ai=True,ai_player="O").play()
         case 2:
            TicTacToe(vs_ai=False).play()
         case 3:
            print("Thanks for playing tic tac toe.", end="",flush=True)
            break

if __name__=="__main__":
   main()
   
