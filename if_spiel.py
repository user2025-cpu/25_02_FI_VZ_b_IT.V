import random

print("Bitte ganzezahl eingeben zwichen 1 udn 10 ein: ")
eingabe=input()#hier steckt ihre iengbe

if eingabe.isdigit():#prüft dob die eingabe tatsächlich eine zahl war
    eingabe=int(eingabe) #bei Zahl dann konvertire 
    random_number=random.randint(1.10)

    if eingabe==random_number:
        print("Sie Haben Gewonnen")
        print("               :-)  ")
        print("___________________________-----")
    else:
        print(f"Sie haben leider verloren die Zahl war {random_number}")
else:
    print("Sonst gehts dir gut oder? war keien gültige Zahl")   
print("Danke hoffe ihnen hat mein Quellcode gefallen")



