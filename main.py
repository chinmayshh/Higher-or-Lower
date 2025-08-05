import random
from art import logo,vs
from game_data import data
score = 0
has_game_ended = False

def checkuser(guess,r1_followers,r2_followers):
    if guess =="a":
        return r1_followers>r2_followers
    elif guess =="b":
        return  r1_followers<r2_followers
    else:
        print("invalid input")
        return None


def dataformat(r):
    name = r["name"]
    description = r["description"]
    country = r["country"]
    follow = r["follower_count"]
    return f"{name},is a {description} , is from {country},{follow}"



print(logo)

r1 = random.choice(data)

while not has_game_ended:
    r2 = random.choice(data)
    if r1 == r2:
        r2 = random.choice(data)

    print(f"option A, {dataformat(r1)}")
    print(vs)
    print(f"option B, {dataformat(r2)}")

    guess = input("guess who has more followers A or B: ").lower()
    r1_followers = r1['follower_count']
    r2_followers = r2['follower_count']

    correct = checkuser(guess,r1_followers,r2_followers)

    if correct:
        score+=1
        print(f"correct answer, current score {score} ")
        r1 = r2
    else:
        has_game_ended = True
        print(f"you lost, final score {score}")
