import random

score = 0

for i in range(5):
    a = random.randint(1, 10)
    b = random.randint(1, 10)

    print(f"What is {a} + {b}?")
    ans = int(input("Answer: "))

    if ans == a + b:
        print("Correct!")
        score += 1
    else:
        print("Wrong!")

print("Your total score:", score)
