import random
def build_standard_deck() -> list[dict]:
    list1 = ["2","3","4","5","6","7","8","9","10","J","Q","K","A"]
    listi2 = ["H", "C", "D", "S"]
    listi_all = []
    for i in list1:
        for j in listi2:
            a = {"rank":i, "suite":j}
            listi_all.append(a)
    return listi_all



# def shuffle_by_suit(deck: list[dict], swaps: int = 5000) -> list[dict]:
#    for num in range(swaps):
#      i = random.randint(1,52)
#      j = random.randint(1,52)
#      x = deck[i]
#      y = deck[j]
#      if y != x:
#         if x["suite"] == "h":
#            print("good")
           
       
# shuffle_by_suit(a ,20)
