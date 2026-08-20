from pypdf import PdfReader as reader
import csv

filename = input("Input the file name without extension (File has to be in the data folder): ")
filepath = "data/"+filename+".pdf"

readerobject = reader(filepath)

#Extracting data
#main page
main_page = readerobject.pages[0]
second_page = readerobject.pages[1]
third_page = readerobject.pages[2]
final_page = readerobject.pages[5]

pages = [main_page,second_page,third_page]

rawdata = {}
rawspelldata = {}

for page in pages:
    #Gets the annotations
    annotations = page["/Annots"]

    #annotation is not the actual data, more like "the annotation exists over there somewhere"
    ##thats why we need to get the object
    #For every annotation, get it's underlying object
    for annotation in annotations:
        obj = annotation.get_object()

        field_name = obj.get("/T")
        field_value = obj.get("/V")

        if field_name:
            rawdata[field_name] = field_value

annotations2 = final_page["/Annots"]

for annotation in annotations2:
    obj = annotation.get_object()

    field_name = obj.get("/T")
    field_value = obj.get("/V")

    if field_name:
        rawspelldata[field_name] = field_value

print(rawspelldata,"\n")

#Validating data
if rawdata["CharacterName"]=="" or rawdata["CLASS  LEVEL"]=="":
    print("Important Fields missing!!")
else:
    #Transforming data into python dict
    playerchar = {
    "Name":rawdata["CharacterName"],
    "Class & Level":rawdata["CLASS  LEVEL"],
    "HP":{
        "Current":int(rawdata["MaxHP"]),
        "Temp":rawdata["TempHP"],
    },
    "Armor Class":int(rawdata["AC"]),
    "State":"Alive",
    "Concentrating":False,
    "Initiative":int(rawdata["Init"]),
    "Race":rawdata["RACE"],
    "Background":rawdata["BACKGROUND"],
    "Speed":rawdata["Speed"],
    "Stats":{
        "STR":int(rawdata["STR"]),
        "DEX":int(rawdata["DEX"]),
        "CON":int(rawdata["CON"]),
        "INT":int(rawdata["INT"]),
        "WIS":int(rawdata["WIS"]),
        "CHA":int(rawdata["CHA"]),
    },
    "Stat Modifiers":{
        "STR":int(rawdata["STRmod"]),
        "DEX":int(rawdata["DEXmod "]),
        "CON":int(rawdata["CONmod"]),
        "INT":int(rawdata["INTmod"]),
        "WIS":int(rawdata["WISmod"]),
        "CHA":int(rawdata["CHamod"])
    },
    "Death Saves":{
        "Success":0,
        "Failure":0,
    },
    "Saving Throw":{
        "Strength":int(rawdata["ST Strength"]),
        "Dexterity":int(rawdata["ST Dexterity"]),
        "Constitution":int(rawdata["ST Constitution"]),
        "Intelligence":int(rawdata["ST Intelligence"]),
        "Wisdom":int(rawdata["ST Wisdom"]),
        "Charisma":int(rawdata["ST Charisma"])
    },
    "Weapon Attacks & Cantrips":[],
    "Skills":{
        "Acrobatics":int(rawdata["Acrobatics"]),
        "Animal Handling":int(rawdata["Animal"]),
        "Arcana":int(rawdata["Arcana"]),
        "Athletics":int(rawdata["Athletics"]),
        "Deception":int(rawdata["Deception"]),
        "History":int(rawdata["History"]),
        "Insight":int(rawdata["Insight"]),
        "Intimidation":int(rawdata["Intimidation"]),
        "Investigation":int(rawdata["Investigation"]),
        "Medicine":int(rawdata["Medicine"]),
        "Nature":int(rawdata["Nature"]),
        "Perception":int(rawdata["Perception"]),
        "Performance":int(rawdata["Performance"]),
        "Persuasion":int(rawdata["Persuasion"]),
        "Religion":int(rawdata["Religion"]),
        "Sleight Of Hand":int(rawdata["SleightofHand"]),
        "Stealth":int(rawdata["Stealth "]),
        "Survival":int(rawdata["Survival"])
    },
    "Senses":{
        "Perception":int(rawdata["Passive1"]),
        "Insight":int(rawdata["Passive2"]),
        "Investigation":int(rawdata["Passive3"])
    },
    "Actions":[str(rawdata["Actions1"]),str(rawdata["Actions2"])],
    "Features & Traits":[],
    "Spellcasting":{
        "Spellcasting stat":rawspelldata["spellCastingAbility0"],
        "Spell Save DC":int(rawspelldata["spellSaveDC0"]),
        "Spell Atk Bonus":int(rawspelldata["spellAtkBonus0"])
    },
    "Cantrips":{},
    "Spells":{},
}

weapon_cantrips = []

weapon_check = 1

for i in range(weapon_check,7):
    #The pdf contains some weird trailing spaces that i couldnt be bothered w
    text= f"Wpn{i} AtkBonus"
    text2 = f"Wpn{i} Damage"
    if i == 2:
        text+= " "
        text2+= " "
    if i == 3:
        text+= "  "
        text2+= " "
    
    #Splitting dmg & dmg type
    dmg=str(rawdata[text2])
    dmg_type=dmg.split(" ")

    if rawdata[text] != None:
        #for weapon 1 only
        if i == 1:
            weapon_cantrips.append({
                "Name":rawdata["Wpn Name"],
                "Bonus":int(rawdata[text]),
                "Damage":dmg_type[0],
                "Damage Type":dmg_type[1],
                "Notes":rawdata[f"Wpn Notes {i}"]
                })
            
            continue

        weapon_cantrips.append({
            "Name":rawdata[f"Wpn Name {i}"],
            "Bonus":int(rawdata[text]),
            "Damage":dmg_type[0],
            "Damage Type":dmg_type[1],
            "Notes":rawdata[f"Wpn Notes {i}"]
        })
    else:
        continue

playerchar["Weapon Attacks & Cantrips"] = weapon_cantrips

#check features & traits
features_traits = []

for i in range(6):
    if rawdata[f"FeaturesTraits{i+1}"]!=None:
        features_traits.append(rawdata[f"FeaturesTraits{i+1}"])
    else:
        break

playerchar["Features & Traits"] = features_traits

#extracting the id for spells from whole dict
spellidlist=[]
spelltype=""
for key,value in rawspelldata.items():
    stringkey = str(key)
    #print(stringkey)
    if key == 'spellHeader0':
        spelltype="C"
        continue
    elif key == 'spellHeader1':
         spelltype="S"

    if spelltype=="C":
        if (stringkey.startswith("spellName") or stringkey.startswith("SpellName")) and rawspelldata[key]!=None and stringkey[len("spellName"):].isdigit():
                        #print("MADE IT HERE")
                        num = stringkey[len("spellName"):]+"C"
                        spellidlist.append(num)
        continue
    
    if (stringkey.startswith("spellName") or stringkey.startswith("SpellName")) and rawspelldata[key]!=None and stringkey[len("spellName"):].isdigit():
            #print("MADE IT HERE")
            num = stringkey[len("spellName"):]
            spellidlist.append(num)

print(spellidlist)

#separating cantrips & spells
cantIds=[]
spellIds=[]

for id in spellidlist:
    idstring=str(id)
    if "C" in idstring:
        natId = idstring.removesuffix("C")
        cantIds.append(natId)
        continue
    spellIds.append(id)

for cantId in cantIds:
    
    playerchar["Cantrips"][int(cantId)]={
        "Name":rawspelldata[f"spellName{cantId}"],
        "Save":rawspelldata[f"spellSaveHit{cantId}"],
        "Casting Time":rawspelldata[f"spellCastingTime{cantId}"],
        "Range":rawspelldata[f"spellRange{cantId}"],
        "Duration":rawspelldata[f"spellDuration{cantId}"],
    }

for spellId in spellIds:

     playerchar["Spells"][int(spellId)]={
        "Name":rawspelldata[f"spellName{spellId}"],
        "Save":rawspelldata[f"spellSaveHit{spellId}"],
        "Casting Time":rawspelldata[f"spellCastingTime{spellId}"],
        "Range":rawspelldata[f"spellRange{spellId}"],
        "Duration":rawspelldata[f"spellDuration{spellId}"],
     }  

print(playerchar)

with open(f'data/output/{filename}.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile, quoting=csv.QUOTE_MINIMAL)
    for key,value in playerchar.items():
        writer.writerow([key,value])

##TODO Spell levels(?)
##TODO Inventory(?)
##TODO Load onto DB's