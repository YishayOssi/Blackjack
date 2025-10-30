from player_io import *

def calculate_hand_value(hand: list[dict]) -> int:
     listi = []
     for i in hand:
          listi.append(i["rank"])

     sum_list = []
     for j in listi:
          if j == "J" or j == "Q" or j == "K":
               sum_list.append(10)
          elif j == "A":
               sum_list.append(1)
          else:
               sum_list.append(int(j))
     return sum(sum_list)
     
        
          
            
def deal_two_each(deck: list[dict], player: dict, dealer: dict) -> None:
     list_of_player = []
     a = deck.pop()
     list_of_player.append(a)
     b = deck.pop()
     list_of_player.append(b)
     player["hand"] = list_of_player

     list_of_dealer = []
     c = deck.pop()
     d = deck.pop()
     list_of_dealer.append(c)
     list_of_dealer.append(d)
     dealer["hand"] = list_of_dealer

     print(calculate_hand_value(player["hand"]))
     print(calculate_hand_value(dealer["hand"]))

     


     
def dealer_play(deck: list[dict], dealer: dict) -> bool:
     while calculate_hand_value(dealer) <= 17:
          list_of_dealer = []
          a = deck.pop()
          list_of_dealer.append(a)
          if calculate_hand_value(dealer) > 21:
               print("You are disqualified!")
               return False
          return True





def run_full_game(deck: list[dict], player: dict, dealer: dict) -> None:
     Initial_pull =  deal_two_each()
     Request_for_action = ask_player_action()


     
   
     



