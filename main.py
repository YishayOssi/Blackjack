from deck import *
from game_logic import *
from player_io import *

if __name__ == "__main__":
 Creating_deck = build_standard_deck()
#  mixing = shuffle_by_suit()
 global player
 global dealer
 player = {"hand": [ ] }
 dealer = {"hand": [ ] }
 run_full_game(Creating_deck, player, dealer)



