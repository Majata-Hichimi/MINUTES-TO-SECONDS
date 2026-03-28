userInput = int(input("ENTER THE NUMBER OF MINUTES : "))

def convertToSeconds(n):
    return n*60

print(f"{convertToSeconds(userInput)} seconds")