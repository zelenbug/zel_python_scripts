import pandas as pd

file = str(input('Input filename (no extension!!)>>'))
file = file + '.csv'
df = pd.read_csv(file, encoding='utf-8')

# https://stackoverflow.com/questions/16108526/how-to-obtain-the-total-numbers-of-rows-from-a-csv-file-in-python
# to get the total number of rows. the column of String ID chosen arbitrarily
count = 0
for i in df['String ID']:
    count = count + 1
    
#does all languages
languages=["en-US","fr-FR","ja-JP","de-DE","es-ES","it-IT","pt-PT","pl-PL","ru-RU","nl-NL","cs-CZ","hu-HU"]

for lang in languages:
    filepath='ubiart-loc/' + lang + '.txt'
    
    #empties file to overwrite it
    empty = open(filepath, "w", encoding="utf-8")
    empty.write("")
    
    #spits out the output into it
    with open(filepath, "a", encoding="utf-8") as f:
        row=0
        while (row<count):
            checkid=pd.isna(df['String ID'][row])
            checklang=pd.isna(df[lang][row])
            checkeng=pd.isna(df['en-US'][row])
            
            #prints it only if the line exists (neither value is nan)
            if (checkid == False and checklang == False):
                print(df['String ID'][row], end='', file=f)
                print('=', end='', file=f)
                print(df[lang][row], file=f)
                
            #will print the english line if other language is missing
            if (checkid == False and checklang == True and checkeng == False):
                print(df['String ID'][row], end='', file=f)
                print('=', end='', file=f)
                print(df['en-US'][row], file=f)
            row=row+1
    print('Printed', lang)
    
#does audio
filepath='ubiart-loc/audio.txt'

#empties file to overwrite it
empty = open(filepath, "w", encoding="utf-8")
empty.write("")

#spits out the output into it
with open(filepath, "a", encoding="utf-8") as f:
    row=0
    while (row<count):
        checkid=pd.isna(df['String ID'][row])
        checkeng=pd.isna(df['en-US'][row])
        
        #prints it only if the line exists (neither value is nan)
        if (checkid == False and checkeng == False):
            print(df['String ID'][row], '=', end='', sep='', file=f)
            print(df['Sound ID'][row], '.wav', sep='', file=f)
        row=row+1
print('Printed audio')

whatever = str(input('I just threw this input in so the Python script doesn''t close>>'))