print('converts timestamps. format them like like 12:34:56.789, if you dont have hours or milliseconds just make them 0')
convertdot = str.maketrans(".", ":") #translates dot to this for splitting
while True:
    time1 = str(input('\ninput starting time >>'))
    time2 = str(input('input ending time >>'))
    #time1 = '12:34:56.789'
    #time2 = '13:36:12:123'
    
    time1 = time1.translate(convertdot)
    split1 = time1.split(':')
    hour1 = int(split1[0])
    mins1 = int(split1[1])
    secs1 = int(split1[2])
    mill1 = int(split1[3])
    minstotal1 = mins1+(hour1*60)
    secstotal1 = secs1+(minstotal1*60)
    milltotal1 = mill1+(secstotal1*1000)
    
    time2 = time2.translate(convertdot)
    split2 = time2.split(':')
    hour2 = int(split2[0])
    mins2 = int(split2[1])
    secs2 = int(split2[2])
    mill2 = int(split2[3])
    minstotal2 = mins2+(hour2*60)
    secstotal2 = secs2+(minstotal2*60)
    milltotal2 = mill2+(secstotal2*1000)
    
    #print('total milliseconds 1', milltotal1)
    #print('total milliseconds 2', milltotal2)
    
    diffmill = milltotal2 - milltotal1 #finds the difference between these times
    diffsec = diffmill // 1000 #gets total seconds
    milluse = diffmill % 1000 #and milliseconds to use
    diffmin = diffsec // 60 #total minutes
    secuse = diffsec % 60 #seconds to use
    diffhour = diffmin // 60 #total hours
    minuse = diffmin % 60 #minutes to use
    houruse = diffhour % 60 #hours to use
    
    #pads with zeroes
    houruse = str(houruse).zfill(2)
    minuse = str(minuse).zfill(2)
    secuse = str(secuse).zfill(2)
    milluse = str(milluse).zfill(3)
    
    print(houruse, ':', minuse, ':', secuse, '.', milluse, sep='')