

def addChar(character, usage):
    print("Meaning: ")
    meaning = input()
    print("Pronounciation: ")
    pronounciation = input()
    print("Tone (1,2,3,4): ")
    tone = input()
    print("Source: ")
    source = input()
    return character, {"meaning":meaning, "pronounciation":pronounciation, "tone":tone, "source":source, "usage":usage}

def addPhrase(phrase, usage):
    print("Meaning: ")
    meaning = input()
    pronounciation = []
    tone = []
    for i in range(len(phrase)):
        print(f"Pronounciation {i}: ")
        pronounciation.append(input())
        print("Tone (1,2,3,4): ")
        tone.append(input())
    print("Source: ")
    source = input()
    return phrase, {"meaning":meaning, "pronounciation":pronounciation, "tone":tone, "source":source, "usage":usage}
