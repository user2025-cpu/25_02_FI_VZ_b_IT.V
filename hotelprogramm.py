zimmerpreis= float(input("Geben sie  den Zimemr Preis für eine Person und nacht ein "))
aufenthaltsdauer= int(input("Geben Sie die Aufenthalsdauer in Nächten ein: "))
alter_kind=int(input("Geben sie jetz bitte das Alter des Kindes ein: "))

if alter_kind <7:
    rabatt=100 #Rabatt für kinder 100%
elif alter_kind <18: 
    rabatt =70  #rabatt für jugendliche 70%  
else:
    rabatt=0 #Rabatt für erwachsene 


kinderpreis=zimmerpreis*aufenthaltsdauer*(1-rabatt/100)

erwachsenenpreis=2*zimmerpreis*aufenthaltsdauer
gesamtpreis=kinderpreis+erwachsenenpreis

print(f" Der Aufenthalt in usnerm Luxushotel beträgt für diese Familie {gesamtpreis}")

