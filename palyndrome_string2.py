'''
Una stringa si dice "palindroma" se resta uguale sia se letta da
sinistra verso destra che da destra verso sinistra (ignorando spazi e
punteggiatura).
 
Ad esempio, la stringa seguente è palindroma:
 
Ed Irene se ne ride.
 
Scrivere un programma che, letta una stringa 'string' da tastiera,
verifichi se la stringa è palindroma, ignorando eventuali spazi e
caratteri di punteggiatura.
 
Organizzare il programma in opportune funzioni che effettuino il calcolo.
'''

import sys


def isPalyndrome(stringa):
    messaggio1= (f"la stringa :{stringa} è palindroma")
    messaggio2= (f"la stringa :{stringa} non è palindroma")
    testo = ignoreSpaziEPunteggiatura(stringa)
    for c in range(len(testo)):
        if testo[c] != testo[len(testo)-1-c]:
            return messaggio2

        
    return messaggio1


def ignoreSpaziEPunteggiatura(stringa):
    result = ""

    for i in stringa:
        if "A"<= i <="Z":
            result += i.lower()
        elif "a"<= i <="z":
            result += i
    
    return result


def getInput():
    while True:
        stringa = input("inserire stringa : ")
        if stringa == "":
            print("inserire stringa...")
            continue
        else:
            break

def main():
    s = getInput()
    print(isPalyndrome(s))


if __name__ == "__main__":
    sys.exit( main() )



    
