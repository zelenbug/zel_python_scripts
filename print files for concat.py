#https://www.geeksforgeeks.org/python/python-list-files-in-a-directory/
import os
f = open("!files.txt", "x")
for x in os.listdir():
    if x.endswith(".mp4"):
        print("file '", x, "'", sep="", file=f)
        
#command: ffmpeg -safe 0 -f concat -i !files.txt -c copy merged.mp4