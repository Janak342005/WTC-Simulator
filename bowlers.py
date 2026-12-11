import random

ballers = ["bumrah",'siraj','boult', 'pandya', 'hussain']

bwoling_stat = {bowler : 0 for bowler in ballers}

possiblity = [0,1,2,3,4,6,"w"]

bowlerPicker = random.choice(ballers)

over = [1,2,3,4,5,6]

over_stat = []


wicket = {'total_wicket':10 , 'current_wicket':0}
runs = 0



for balls in over:
    ball_score = random.choice(possiblity)

    if ball_score == "w":
        wicket['total_wicket'] -= 1
        wicket["current_wicket"] += 1
    else:
        runs += ball_score


    over_stat.append(ball_score)



overall = (f"bowler: {bowlerPicker}, wickets: {wicket['total_wicket']}, runs: {runs}  ")

print(overall)