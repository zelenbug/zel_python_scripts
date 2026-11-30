print('Converts some text to Pig Latin. Individual words and sentences still work.\nQuotation marks and apostrophes are a little screwed for now')
import string #need it for removing punctuation
while True:
	text = str(input('\nInput >>'))
	print() #linebreak
	splittext = text.split(' ')
	splitlen = len(splittext)
	sentence=''
	for ii in range(0, splitlen): #goes through every word
		word = splittext[ii]
		
		textlower = word.lower()
		firstletr = textlower[0]
		
		isupper = word[0].isupper() #only doing this because python is case sensitive
		
		# -------------------------------------------------------
		# strips punctuation and separates it
		# -------------------------------------------------------
		
		#hacky way to find punctuation
		puncexc = textlower.find("!")
		if puncexc == -1:
			puncexc = 1000
		puncdot = textlower.find(".")
		if puncdot == -1:
			puncdot = 1000
		puncque = textlower.find("?")
		if puncque == -1:
			puncque = 1000
		puncquo = textlower.find('"')
		if puncquo == -1:
			puncquo = 1000
		puncol = textlower.find(":")
		if puncol == -1:
			puncol = 1000
		puncsem = textlower.find(";")
		if puncsem == -1:
			puncsem = 1000
		puncamp = textlower.find("&")
		if puncamp == -1:
			puncamp = 1000
		punccom = textlower.find(",")
		if punccom == -1:
			punccom = 1000
		
		#then it identifies the range for the punctuation
		firstpunc = min(puncexc, puncdot, puncque, puncquo, puncol, puncsem, puncamp, punccom)
		textlen = len(textlower)
		
		#appends it together
		endpunct=''
		for iii in range(firstpunc, textlen):
			endpunct = endpunct+textlower[iii]
		
		#and removes punctuation https://www.geeksforgeeks.org/python/python-remove-punctuation-from-string/
		translator = str.maketrans('', '', string.punctuation)
		textlower = textlower.translate(translator)
		
		# -------------------------------------------------------
		# actual word processing
		# -------------------------------------------------------
		
		if firstletr == 'a' or firstletr == 'e' or firstletr == 'i' or firstletr == 'o' or firstletr == 'u':
			#starts from a vowel
			if isupper == True: #makes it caps again. only capitalizes the first letter
				textlower = textlower.capitalize()
				
			textoutput = textlower + '-way'
			#print(textoutput)
			
		else:
			#starts from a consonant
			#hacky way to check where the vowels start
			firstvowa = textlower.find("a")
			if firstvowa == -1:
				firstvowa = 1000
			firstvowe = textlower.find("e")
			if firstvowe == -1:
				firstvowe = 1000
			firstvowi = textlower.find("i")
			if firstvowi == -1:
				firstvowi = 1000
			firstvowo = textlower.find("o")
			if firstvowo == -1:
				firstvowo = 1000
			firstvowu = 1000 #repeats this in case it does start with q
			if firstletr != 'q': #skip "qu"
				firstvowu = textlower.find("u")
				if firstvowu == -1:
					firstvowu = 1000
			# even hackier. checks for y as a vowel as long as its not the starting letter (so it can interpret 'python' corrrectly for example)
			firstvowy = 1000 #repeats this in case it does start with y
			if firstletr !='y':
				firstvowy = textlower.find("y")
				if firstvowy == -1:
					firstvowy = 1000
			
			#then it identifies the lowest number with any of these
			firstvow = min(firstvowa, firstvowe, firstvowi, firstvowo, firstvowu, firstvowy)
			
			consonants = ''
			if firstvow !=1000: 
				for i in range(0, firstvow): #goes through and moves consonants. if theres no vowels it doesnt bother
					firstletr = textlower[0]
					consonants = consonants+firstletr
					textlower=textlower[1:]
				
			if isupper == True: #makes it caps again. only capitalizes the first letter
				textlower = textlower.capitalize()
			
			textoutput = textlower + '-' + consonants + 'ay'
			#print(textoutput)
		
		# if punctuation is its own "word" it doesnt print it
		if firstletr == '!' or firstletr == '.' or firstletr == '?' or firstletr == '"' or firstletr == ':' or firstletr == ';' or firstletr == '&' or firstletr == ',':
			textoutput=''
		
		# -------------------------------------------------------
		# creates sentences
		# -------------------------------------------------------
			
		sentence = sentence + ' ' + textoutput + endpunct #appends words back together, with the end punctuation
		
	sentence = sentence.strip() #strips spaces
	print(sentence)
	print('\n--------')