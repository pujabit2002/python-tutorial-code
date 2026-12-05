text="Puja kumari is a good coder and is learning python"
#output ye aana chahiye:- python learning is and coder good a is kumari Puja
word_list=text.split()
word_list=word_list[::-1]
print(word_list)    #output:-['python', 'learning', 'is', 'and', 'coder', 'good', 'a', 'is', 'kumari', 'Puja']

#but output jo aaya wo tho list mai aaya hai tho hmm joining kr sakkte hai.
text2="Puja kumari is a good coder and is learning python"
words_list2=text.split()
words_lis2t=words_list2[::-1]
print(" ".join(words_list2))            #output:-Puja kumari is a good coder and is learning python














