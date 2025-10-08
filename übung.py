a=5
b=3
c=a/b


print(a/b)
print("DAs Ergebnis ist:")

#Vor- und Nachteile Interpreter sowie Compiler (Prüfung) und Sprachen für Compiler und interpreter (WDH)
#Vorteile Interpreter Während der Laufzeit Code ausgefürt kei Übersetzungschrit nötig
#Nachteile Da Zeile für Zeile aussgefürt wird, benötige es mehr Leistung  also langsamer, Quellcode mus simmer vorhanden 

#Compiler Vorteil: Schnelelr Ausführung weil Code berits vorher in Machinencode übersetzt wird. Zweitebs Wir brauchen keinen Quellcode für die Ausführung nur die 

#Nachteile: Länger Entwiklungszeit  wegen der Kompilirung Zweitens leider Platform abhänig 

# d.h. für jede Platform oder architektur muss es exakte kompiliert werden 

variable1name = "Anna"

variable2alter = 14 

variable3hohe = 1.95


#Ausgabe
print(f"{variable1name} ist {variable2alter} {variable3hohe} groß")



kapital=60000 #Kredithoe
zinsatz=4
laufzeit=6

zinsen = kapital*(zinsatz/100)*laufzeit
print(f"Die Zinsen beträgt alleine {zinsen}")

gesamtpreis =zinsen+kapital

print(f"Der Gesamtpreis beträgt {gesamtpreis}")
