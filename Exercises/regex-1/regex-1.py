import re

# Define the text
text = """
Het was een prachtige lenteochtend. De zon scheen helder en de vogels zongen vrolijk. In een klein dorpje, omringd door groene velden, begon de dag zoals elke andere. Mensen gingen naar hun werk, kinderen speelden op straat en de winkels openden hun deuren. De lucht was fris en de geur van bloemen vulde de omgeving.
Anna liep door het dorp, genietend van de rust en schoonheid om haar heen. Ze groette de bakker, die druk bezig was met het bakken van brood. De geur van versgebakken brood was onweerstaanbaar en veel! Anna besloot een paar broden te kopen voor het ontbijt. Ze liep verder naar de markt, waar de kraampjes vol lagen met verse groenten en fruit.
Op de markt ontmoette Anna haar vriendin Lisa. Ze hadden elkaar al een tijdje niet gezien en waren blij om weer bij te praten. Lisa vertelde over haar nieuwe baan en Anna deelde haar plannen voor een vakantie. Ze lachten en genoten van elkaars gezelschap. De tijd vloog voorbij en voordat ze het wisten, was het middag.
Anna en Lisa besloten samen te lunchen in het kleine café aan de rand van het dorp. Het café was gezellig en de geur van koffie hing in de lucht. Ze bestelden hun favoriete gerechten en praatten verder over hun leven. Het was een heerlijke middag vol vriendschap en plezier, een echt succes! Na de lunch gingen ze weer hun eigen weg.
Anna liep terug naar huis, genietend van de zon die langzaam onderging. De lucht kleurde rood en oranje, en het was een prachtig gezicht tot en met! Ze voelde zich gelukkig en tevreden. Thuis aangekomen, maakte ze een kop thee en ging zitten in haar favoriete stoel. Ze dacht terug aan de fijne dag die ze had gehad.
De avond viel en de sterren verschenen aan de hemel. Anna keek naar buiten en voelde zich dankbaar voor alles wat ze had. Ze besloot een boek te lezen voordat ze naar bed ging. Het was een spannend verhaal en ze kon niet stoppen met lezen de! De tijd vloog voorbij en voordat ze het wist, was het iets na 2!
Anna legde het boek weg en ging naar bed. Ze voelde zich moe maar voldaan. Ze dacht aan de mooie momenten van de dag en viel in een diepe slaap. De volgende ochtend werd ze wakker met een glimlach op haar gezicht. Ze was klaar voor een nieuwe dag vol avonturen en vreugde, zonder examens! Het leven in het kleine dorpje was eenvoudig maar prachtig.
"""

# Regex om woorden of decimale getallen te vinden die eindigen op een uitroepteken
#chal1 = re.findall(r"\w+!",text)
#print(chal1)
# Zoek naar alle woorden of decimale getallen die eindigen op een uitroepteken

# Verwijder het laatste uitroepteken van elk woord
#clean = re.sub(r"\w+!","",text)
#print(clean)
# Voeg de woorden samen in een zin en voeg op het einde een uitroepingsteken toe
# chal1 = re.findall(r"\w+!",text)
# result=''
# for word in chal1:
#     result += word.strip("!") + ' '
#print(f"{result}!")
#Zorg ervoor dat je zin start met een hoofdletter
# print(f"{result.capitalize()}!")

# ssolution:
pattern = r'[\w\d]+\!'

words_with_exclamation = re.findall(pattern, text)

words_without_exclamation = [word[:-1] for word in words_with_exclamation]

sentence = ' '.join(words_without_exclamation) + '!'

print(sentence.capitalize())
