

def addChar(character):
    print("Meaning: ")
    meaning = input()
    print("Pronounciation: ")
    pronounciation = input()
    print("Tone (1,2,3,4): ")
    tone = input()
    return character, {"meaning":meaning, "pronounciation":pronounciation, "tone":tone}

def addPhrase(phrase):
    print("Meaning: ")
    meaning = input()
    pronounciation = []
    for i in range(len(phrase)):
        print("Pronounciation: ")
        pronounciation.append(input())
    print("Tone (1,2,3,4): ")
    tone = input()
    return phrase, {"meaning":meaning, "pronounciation":pronounciation, "tone":tone}