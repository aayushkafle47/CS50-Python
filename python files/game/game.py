import random
while True:
    try:
        n=int(input('Level: '))
        if n<=0:
            continue
        else:
            break
    except ValueError:
        continue
ans=random.randint(1,n)
while True:
    try:
        guess=int(input('Guess: '))
        if guess<=0:
            continue
        elif guess>ans:
            print('Too large!')
            continue
        elif guess<ans:
            print('Too small!')
            continue
        else:
            print('Just right!')
            break
    except ValueError:
        continue





