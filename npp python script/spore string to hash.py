# converts hash to string, based on the function in sporemodder fx

# https://github.com/Spore-Community/SporeModder-FX/blob/master/src/sporemodder/HashManager.java
#	public int fnvHash(String string) {
#		char[] lower = string.toLowerCase().toCharArray();
#        int rez = 0x811C9DC5;
#        for (int i = 0; i < lower.length; i++) {
#        	rez *= 0x1000193;
#        	rez ^= lower[i];
#        }
#        return rez;
#	}

# also partly referenced from https://superuser.com/questions/609028/how-can-i-sort-the-lines-in-a-text-file-by-the-length-of-each-line-in-notepad

from Npp import editor
from Npp import console

lines = editor.getText().split("\n")
currentline=0
newlines=[]

while currentline < len(lines):
    string=lines[currentline]
    string=string.lower().replace('\r','').strip() #makes it lowercase, removes linebreaks, strips leading/trailing spaces
    lower=list(string)
    rez = 0x811C9DC5
    i=0
    while i < len(lower):
        rez = rez * 0x1000193 & 0xFFFFFFFF
        rez = rez ^ ord(lower[i])
        i=i+1

    # https://stackoverflow.com/questions/12638408/decorating-hex-function-to-pad-zeros
    line="{0:#0{1}x}".format(rez,10)
    #then it appends the rest of the line
    line=line+'|'+lines[currentline]
    newlines.append(line)
    currentline=currentline+1
    
editor.setText("\n".join(newlines))