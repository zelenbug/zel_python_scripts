print('input numbers besides 0 to find the mean of. type 0 to stop counting')
while True:
	amt=0
	sum=0
	num=1
	while num != 0:
		num=float(input('enter>>'))
		if num!=0:
			amt=amt+1
			sum=sum+num
	mean=sum/amt
	print('\namount:', amt, '\nsum:', sum, '\nmean:', mean, '\n')