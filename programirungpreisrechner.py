#variablen
tastatur = "Produckt 1"
maus =    "Produckt 2"
usb_stick = "Produckt3"

#Dic mit preisen 
preis = {
    "Produckt 1" : 1.00,
    "Produckt 2" : 2.00,
    "Produckt 3" : 3.00
}


#input eingabe
Produckt = input("Bitte Produkt nenen:")
Nettopreis = float(input("bitte Preis eingeben"))
Stückzahl = int(input("anzahl"))

#print ausgabe
print(Produckt + Nettopreis + Stückzahl)
