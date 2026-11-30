print('Converts seconds to minutes and hours. Integer values only')
while True:
	print('Select conversion mode. 1 converts seconds to hours and minutes, 2 converts minutes to hours and minutes')
	mode = int(input('Select mode>>'))
	if mode==1: #seconds
		sec=1
		while sec != 0:
			print()
			sec = int(input('Input seconds (0 to exit)>>'))
			
			#under an hour
			if sec<3600:
				min = sec//60
				
				min60 = min*60
				remsec = sec - min60
				
				if remsec>=10:
					print(min, ':', remsec, sep='')
				if remsec<10:
					print(min, ':0', remsec, sep='')
					
			if sec>=3600:
				min = sec//60
				
				min60 = min*60
				remsec = sec - min60
				
				hour = min//60
				
				hour60 = hour*60
				remmin = min - hour60
				
				if (remsec>=10 and remmin>=10):
					print(hour, ':', remmin, ':', remsec, sep='', end='')
				if (remsec<10 and remmin>=10):
					print(hour, ':', remmin, ':0', remsec, sep='', end='')
				if (remsec>=10 and remmin<10):
					print(hour, ':0', remmin, ':', remsec, sep='', end='')
				if (remsec<10 and remmin<10):
					print(hour, ':0', remmin, ':0', remsec, sep='', end='')
				
				if hour<24:
					print()
				if hour>=24:
					print(' (', hour//24, ' days)', sep='')
					
	if mode==2: #minutes
		min=1
		while min != 0:
			print()
			min = int(input('Input minutes (0 to exit)>>'))
				
			hour = min//60
			hour60 = hour*60
			remmin = min - hour60
			
			if (remmin>=10):
				print(hour, ':', remmin, ':00', sep='', end='')
			if (remmin<10):
				print(hour, ':0', remmin, ':00', sep='', end='')
				
			if hour<24:
				print()
			if hour>=24:
				print(' (', hour//24, ' days)', sep='')