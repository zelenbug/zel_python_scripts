import random
while True:
    numkeysmashes = int(input('input the amount of keysmashes to generate>>'))
    minlength = int(input('input the minimum length of keysmashes>>'))
    maxlength = int(input('input the maximum length of keysmashes>>'))
    
    letters = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
    print()
    while numkeysmashes>0:
        randomlength = random.randint(minlength, maxlength)
        while randomlength>0:
            letterint = random.randint(0, 25)
            randomletter = letters[letterint]
            print(randomletter, end='')
            randomlength=randomlength-1
        print()
        numkeysmashes=numkeysmashes-1
    print()