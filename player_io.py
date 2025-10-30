def ask_player_action() -> str:
    while True:
     User_selection = input("Please select s or h:")
     if User_selection == "s" or User_selection == "h":
        return User_selection.upper()
     else:
        continue
