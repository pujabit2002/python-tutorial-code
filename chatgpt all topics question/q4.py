"""

Word and String Analyzer
Intermediate to Advanced
Problem: Create a Python program that analyses a sentence entered by the user and performs different string operations.
Requirements
1. Take a sentence as input from the user.
2. Count the total number of characters.
3. Count the number of vowels and consonants.
4. Count the total number of words.
5. Find the longest word in the sentence.
6. Reverse each word without changing the word order.
7. Find duplicate words.
8. Count the frequency of each word using a dictionary.
9. Remove duplicate words while maintaining their original order.
10. Ignore uppercase and lowercase differences while counting word frequency.
11. Handle invalid input using exception handling.
"""

def count_vowels_consonants(sentence):
    vowels = 0
    consonants = 0

    for char in sentence.lower():
        if char.isalpha():
            if char in "aeiou":
                vowels += 1
            else:
                consonants += 1

    return vowels, consonants


def find_longest_word(words):
    longest = ""

    for word in words:
        if len(word) > len(longest):
            longest = word

    return longest


def reverse_each_word(words):
    reversed_words = []

    for word in words:
        reversed_words.append(word[::-1])

    return " ".join(reversed_words)


def count_word_frequency(words):
    frequency = {}

    for word in words:
        frequency[word] = frequency.get(word, 0) + 1

    return frequency


def find_duplicate_words(frequency):
    duplicates = []

    for word, count in frequency.items():
        if count > 1:
            duplicates.append(word)

    return duplicates


def remove_duplicate_words(words):
    unique_words = []

    for word in words:
        if word not in unique_words:
            unique_words.append(word)

    return unique_words


try:
    sentence = input("Enter a sentence: ")

    if not sentence.strip():
        raise ValueError("Sentence cannot be empty.")

    # Convert sentence into lowercase words
    words = sentence.lower().split()

    # Character count
    total_characters = len(sentence)

    # Count vowels and consonants
    vowels, consonants = count_vowels_consonants(sentence)

    # Word count
    total_words = len(words)

    # Longest word
    longest_word = find_longest_word(words)

    # Reverse each word
    reversed_sentence = reverse_each_word(words)

    # Word frequency
    frequency = count_word_frequency(words)

    # Duplicate words
    duplicates = find_duplicate_words(frequency)

    # Remove duplicate words
    unique_words = remove_duplicate_words(words)

    print("\n----- String Analysis -----")

    print("Original Sentence:", sentence)
    print("Total Characters:", total_characters)
    print("Total Words:", total_words)
    print("Vowels:", vowels)
    print("Consonants:", consonants)
    print("Longest Word:", longest_word)
    print("Reversed Words:", reversed_sentence)
    print("Word Frequency:", frequency)
    print("Duplicate Words:", duplicates)
    print("Unique Words:", unique_words)

except ValueError as error:
    print("Error:", error)

