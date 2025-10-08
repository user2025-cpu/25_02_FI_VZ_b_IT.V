print("Bitte trage zunächst deienn benutzernamen ein ")
username=input()

print("Bitte trage dein passwort ein mindetens 35 zeichen ")
passwort=input()

print("regestrirugn erfolgreich")
print("_______")


#login
print("Gib bitte jetzt deienn nutzernamen ein: ")
passwort_länge = "35zeichen"
input_username=input()

if  passwort_länge=input(passwort_länge):
    print("dein passwort ist zu kurz")

if input_username==username:
    print("Sie haben ihren benutzernamen richtig eingegebn ")
    print("gebe jetz dein passwort ein")
    input_passwort=input()

    if input_passwort==passwort:
        print("Einloggen erfolgreich") 
    else:
        print("Login  falsch")
else:
    print("Benutzernam falsch")
