import random
def errorCheck(diffScores):
    if len(diffScores) != 4:
        return True
    for score in diffScores:
        if not score.isdigit():
            return True
    return False

def createNew():
    scoreFile = open("scoreFile.txt", "w")
    scoreFile.write("0\n0\n0\n0")
    print("File created")
    scoreFile.close()
    
try:
    open("scoreFile.txt", "x")
    createNew()
except:
    scoreFile = open("scoreFile.txt", "r")
    diffScores = scoreFile.read().splitlines() 
    print("File read")
    scoreFile.close()
    if errorCheck(diffScores):
        print("Error found, remaking score file...")
        createNew()
    
        
alphabet = "abcdefghijklmnopqrstuvwxyz"
madeUpWord = []
def modeValidate(urInput):
    if not urInput.isdigit():
        print("Please type one of the option numbers")
        return False
    elif int(urInput) not in range(1, 5):
        print("Please type a number corresponding to a choice")
        return False
    else:
        return True
def validationMessage(urInput):
    if not urInput.isalpha():
        print("Word contains things that aren't letters")
        return False
    if len(urInput) > 5:
        print("Word too long")
        return False
    elif len(urInput) < 5:
        print("Word too short")
        return False
    else:
        return True
    
print("Nonsensical wordle")
print("Select your mode:")
print("1. Easy\n2. Medium\n3. Hard\n4. Really hard\n")

numChoice = input("Choice: ")
while not modeValidate(numChoice):
    print("Input does not correspond to choice")
    print("Please enter one of the numbers that do.")
    numChoice = input("Choice: ")
    
numChoice = int(numChoice)-1

difficulties = ["Easy", "Medium", "Hard", "Really hard"]
choice = difficulties[numChoice]
while len(madeUpWord) < 5:
    randomLetter = random.choice(alphabet)
    if choice != "Really hard":
        if randomLetter not in madeUpWord:
            madeUpWord.append(randomLetter)
    else:
        madeUpWord.append(randomLetter)

foundWord = list("\u2588"*5)
lettersUsed = []
wrongSpots = []
if choice == "Easy":
    chances = 10
elif choice == "Medium":
    chances = 7
elif choice == "Hard":
    chances = 5
else:
    chances = 5
    print("You can now get repeated letters in a word")
chances = range(1, chances + 1)
for chance in chances:
    print("----------------------------------------")
    print(f"You have {len(chances)-chance+1} chances left")
    urInput = input("Guess the word: ").lower()
    while not validationMessage(urInput):
        urInput = input("Guess the word: ").lower()
    joinedWord = "".join(madeUpWord)
    if urInput == joinedWord:
        print("----------------------------------------")
        print("You win")
        diffScores[numChoice] = str(int(diffScores[numChoice]) + 1)
        break
    else:
        index = 0
        results = []
        for letter in madeUpWord:
            if urInput[index] not in lettersUsed:
                lettersUsed.append(urInput[index])
            if urInput[index] == letter:
                results.append("Green")
                foundWord[index] = letter
                if letter in wrongSpots:
                    wrongSpots.remove(letter)
            elif urInput[index] in madeUpWord:
                results.append("Yellow")
                if urInput[index] not in wrongSpots:
                    wrongSpots.append(urInput[index])
            else:
                results.append("Red")
            index+=1
        print(results)
        print("Letters found: "+"["+"".join(foundWord)+"]")
        wrongSpots.sort()
        lettersUsed.sort()
        print("Letters in wrong spot: "+", ".join(wrongSpots))
        print("Letters used: "+", ".join(lettersUsed))
print("----------------------------------------")
print("The word of today is: "+ joinedWord)
print("This is probably not a word\n")
print("Win count: ")
diffIndex = 0
for difficulty in difficulties:
    print(f"{difficulty}: {diffScores[diffIndex]}")
    diffIndex+=1
print("Run again to play again")
scoreFile = open("scoreFile.txt", "w")
scoreFile.write("\n".join(diffScores))
scoreFile.close()