"""
Filename: trivia_game.py
Author: <Fontaine, Michael>
Created: <9/11/2025>
Instructor: Holtslander
"""

score=0
correct=0
q1 = input("How many countries are in the the world\n")
if q1 == "195":
        score = score + 2
        correct = correct + 1
else:
    if score > 0:
     score = score - 1
    print(score,correct)

q2 = input("What country has the most snake species\n")
if q2 == "Mexico":
    score = score + 5
    correct = correct + 1
else:
      if score > 0:
        score = score - 1
print(score,correct)

q3 = input("What food chain has the most franchises in the world?\n"). lower()
if q3 == "Mixue Bingcheng":
    score = score + 5
    correct = correct + 1
else:
     if score > 0:
        score = score - 1
print(score,correct)

q4 = input("What country produces the most agriculture?\n"). lower ()
if q4 == "China":
    score = score + 2
    correct = correct + 1
else:
    if score > 0:
        score = score - 1

q5 = input("What is the most watched tv show?\n").lower()
if q5 == "Squid Game":
    score = score + 2
    correct = correct + 1
else:
    if score > 0:
        score = score - 1
print(score,correct)

q6 = input("Most used Card in Clash Royale?\n").lower()
if q6 == "Hog Rider":
    score = score + 2
    correct = correct + 1
else:
    if score > 0:
        score = score - 1
print(score,correct)

q7 = input("Who has more Super Bowls, New York Jets or Giants?\n").lower()
if q7 == "Giants":
    score = score + 4
    correct = correct + 1
else:
    if score > 0:
      score = score - 1
print(score,correct)

q8 = input("What county kills the most Cows?\n").lower()
if q8 =="United States":
    score = score + 2
    correct = correct + 1
else:
    if score > 0:
        score = score - 1
print(score,correct)

q9 = input("What country has the most hackers?\n").lower()
if q9 == "China":
    score = score + 2
    correct = correct + 1
else:
    if score > 0:
        score = score - 1
print(score,correct)

q10 = input("What country has the most bald people?\n").lower()
if q10 == "Spain":
    score = score + 2
    correct = correct + 1
else:
    if score > 0:
        score = score - 1

print(score,correct)
print('Thanks for playing')