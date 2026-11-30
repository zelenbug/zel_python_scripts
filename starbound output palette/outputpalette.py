# https://pillow.readthedocs.io/en/stable/index.html youll need that
print('''Reads an image with a color palette for Starbound (for an item or species) row-by-row and 
outputs it in a format actually usable for Starbound. The first row is the colors for the 
game to replace with each color option, the second row is just spacing and gets ignored, and 
the rest of the rows have individual color choices.

Clothes will need 12 colors (see "ex1.png"), with the first one being the default color 
and the rest being standard dye colors. You can add additional columns onto this example to 
add more colors that will be replaced in a clothing item!

Humanoid species or other things (see "ex2.png", which is palettes from monsters that 
spawn in forest biomes) can have more color choices, but, for humanoid species, keep in mind 
that every individual row will only output a single color option! You'll have to read 
separate files if you have a species with separate color options.''')

# reference https://stackoverflow.com/questions/65645044/get-hex-color-code-coordinate-of-the-pixel-in-a-image

from PIL import Image
while True:
    filename=str(input('\nInput filename (no extension) of png to read >>'))
    filename = filename + '.png'
    img = Image.open(filename)
    pixels = img.load()
    width, height = img.size
    
    #reads the first row for replacing colors
    defaultcolors = []
    for x in range(width):
        r, g, b, a = pixels[x, 0]
        thiscolor = f"{r:02x}{g:02x}{b:02x}"
        defaultcolors.append(thiscolor)
    
    #starts from the third row
    for y in range(2, height):
        print('{ "', end='')
        #reads individual pixels
        for x in range(width):
            r, g, b, a = pixels[x, y]
            thiscolor = f"{r:02x}{g:02x}{b:02x}"
            #then outputs them with the replaced color
            print(defaultcolors[x], '" : "', thiscolor, '"', end='', sep='')
            
            #prints comma if its not the last variable
            if x != width-1:
                print(', "', end='', sep='')
        #end of the row
        print(' }', end='')
        
        #prints comma if its not the last variable
        if y != height-1:
            print(',')