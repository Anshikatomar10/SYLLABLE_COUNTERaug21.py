#THE CHALLANGE 
#write a program that counts the syllabels in a word 
#RULES 1. input is a single word string.,2. output is the total no of syllabels.
# 3. count each vowel (A,E,I,O,U,Y ) as one syllable .,4. do not count silent "E" at the end .
#consecutive vowels count as only one vowel.

word = input("enter only one word string ")
count = 0
prev_was_vowel = False
#1.  for loop to count the number of vowels in the word 
for elemnts in word :
    if(elemnts in "aeiouy") and (prev_was_vowel == False):
        count = count + 1 
        prev_was_vowel = True
    elif(elemnts not in "aeiouy"):
        prev_was_vowel = False     
# 2. adjust for the silent "E" (no indentation needed)      

if(word.endswith("e")):
    count = count - 1

print(count)    