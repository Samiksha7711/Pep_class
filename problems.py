# WAP TO DISPLAY A USER ENTERED NAME FOLLOWED BY GOOD AFTERNOON USING INPUT() FUNCTION


#string = input("enter your name: ")
# print("Good Afternoon " ,string)

# USE STRING FUNCTIONS:-
# letter = '''Dear <|Name|>,
# You are selected!
# <|Date|>'''
# print(letter.replace("<|Name|>","Samiksha").replace("<|Date|>","12 January 2026"))

#wap to detect double space in as string
# word = "Samiksha is a good  girl"
# print(word.find("  ")) --if space will be there it will tell the index no, if not it will give -1 automaticaly
# print(len(word))
#REPLACE THE DOUBLE SPACE FROM ABOVE PROBLEM WITH SINGLE SPACE
word = "Samiksha is a good  girl"
print(word.replace("  "," "))