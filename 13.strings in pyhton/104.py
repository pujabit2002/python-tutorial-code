"""
Q104: Unique Words Count
Take a paragraph as input. Print the count of unique words in it (case 
insensitive).
"""
def count_unique_words(paragraph:str):
    words=paragraph.split()
    print(len(set(words)))
paragraph="python is great and python is fun and learning python is the best"
print(count_unique_words(paragraph))