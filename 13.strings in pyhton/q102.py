"""
Q102: Longest Word
Take a sentence as input. Print the longest word in it
"""
def print_longest_word(sentence:str):
    words=sentence.split()
    longest_count=0
    longest_word=""
    for word in  words:
        if len(word)>longest_count:
            longest_count=len(word)
            longest_word=word
    print(longest_word)
sentence="Puja is learning python programming every single day"
print_longest_word(sentence)

#2nd method 
def print_word(sentence:str):
    word=sentence.split()
    print(max(word,key=lambda x:len(x)))
sentence1="Puja is learning python programming every single day"
print_word(sentence1)