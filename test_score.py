import random

players = ["rohit","virat","bumrah","siraj","gill","pant"]

sample = random.sample(players, k=3)


stat = {player: 0 for  player in sample}



for player in sample:
    run = random.randint(0,200)

    stat[player] = run





    


print(stat)








