import random

class guessing_game:
    def __init__(self):
        self.game_played=0
                


    def game_menu(self):
         print("GAME MENU....")
         print("=====================")
         print("NUMBER GUESSING GAME")
         print("=====================")
         print("DIFFICULTY LEVELS")
         print("==================")
         print("1.EASY")
         print("2.MEDIUM")
         print("3.HARD")
         print("4.PRESS 4 TO EXIT")
         choose=int(input("ENTER YOUR CHOICE:"))
         print("====================")
         return choose

    def start_game(self):
       
       print("GAME STARTS")
       ch='y'
     

       while ch!='n':
         menu=self.game_menu()
         if menu==1:
          print("EASY LEVEL")
          print("==========")
          print("THERE WILL BE 5 CHANCES...")
          val=random.randint(1,50)
          for i in range(1,6):
           choice=int(input("ENTER YOU CHOICE:"))
           if val==choice:
              print("GAME WON..")
              print("\n YOUR LAST GUESS:",choice, "\n THE ACTUAL NUMBER:",val)
              break
           elif val<choice:
              print("GO LOWER..")
              
           elif val>choice:
              print("GO HIGHER..")
             
          if val!=choice:
              print("\n YOU LOSE \n YOUR LAST GUESS:",choice, "\n THE ACTUAL NUMBER:",val)

           
         elif menu==2:
          print("MEDIUM LEVEL")
          print("============")
          print("THERE WILL BE 10 CHANCES...")
          val=random.randint(1,500)
          for i in range(1,11):
              choice=int(input("ENTER YOU CHOICE:"))
              if val==choice:
               print("GAME WON..")
               print("\n YOUR LAST GUESS:",choice, "\n THE ACTUAL NUMBER:",val)
               break
              elif val<choice:
               print("GO LOWER..")             
              elif val>choice:
                print("GO HIGHER..")
          if val!=choice:
               print("\n YOU LOSE \n YOUR LAST GUESS:",choice, "\n THE ACTUAL NUMBER:",val)
         elif menu==3:
          print("HARD LEVEL")
          print("==========")
          print("THERE WILL BE 15 CHANCES")
          val=random.randint(1,1000)
          for i in range(1,16):
           choice=int(input("ENTER YOU CHOICE:"))
           if val==choice:
              print("GAME WON..")
              print("\n YOUR LAST GUESS:",choice, "\n THE ACTUAL NUMBER:",val)
              break
           elif val<choice:
             print("GO LOWER..")             
           elif val>choice:
             print("GO HIGHER..")
          if val!=choice:
             print("\n YOU LOSE \n YOUR LAST GUESS:",choice, "\n THE ACTUAL NUMBER:",val)
         else:
          print("INVALID ENTRY")

         self.game_played+=1
         print("\n DO YOU WANT TO PLAY THIS AGAIN...PRESS Y\n IF YOU WANT TO QUIT PRESS N\n")
         ch=input("ENTER YOUR CHOICE:")
         print("TOTAL GAME PLAYED:",self.game_played)

         
      

      
    


player=guessing_game()
player.start_game()