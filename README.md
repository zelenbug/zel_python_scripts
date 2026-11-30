Various Python scripts I've coded

cell to creature converter.py - for Spore, converts .cll files to .crt files. You'll need to get their xml with something like https://tools.sporecommunity.com/asset#PngXmlModel first

hue to hueshift.py - converts hue to a value you can use in the Hue/Saturation panel in Paint.NET

keysmash gen.py - generates a set amount of keysmashes with a set min/max length

mean.py - finds the amount, sum and mean of any numbers inserted until you insert a 0

pig latin convert2.py

print files for concat.py - to be used with a ffmpeg command (like "ffmpeg -safe 0 -f concat -i !files.txt -c copy merged.mp4"), which will concatenate videos from !files.txt

seconds minutes converter.py - converts seconds or minutes to hours and minutes or vice versa

video timestamp diff calc.py - calculates difference between two timestamps, at least as viewed in mpc-hc. I also use this to crop videos with ffmpeg cleanly

---

the files in "npp python script" are to be used with the Notepad++ Python Script plugin!!! You put the .py files into Notepad++\plugins\PythonScript\scripts

spore string to hash.py - calculates a hash from every single line in the open document. It outputs like "0xbc2c0be9|test"; if you need some extra spacing between the hash and the string, you can edit line 37 in the .py file to change the '|' to ' | '

---

starbound output palette/outputpalette.py

I have a pretty thorough explanation of how to use it in the file. It reads a formatted image and outputs a palette based on that that you can use for Starbound mods, for species or clothes or other recolorable items. You can try it on the example files I've included. Note that you'll need to install Pillow first

---

ubiart loc gen/ubiart loc.py

May be unfinished, I'm not sure. This is for Rayman Origins mods, it uses an .ods spreadsheet (which you save and export again as a .csv file!!!) to output ubiart-loc files for every language for each string ID. The included txt file has all the vanilla description IDs in order. Note that you'll need to install Pandas first.