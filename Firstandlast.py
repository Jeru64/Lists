def match_words(words):
    ctr=0
    ist=[]
    for word in words:
        if len(word) > 1 and word[0] == word[-1]:
            ctr += 1
            ist.append(word)
    
    print("List or words with matching first and last letters\n",ist)
    return ctr
count=match_words(['abc', 'xyz', 'aba', '1221'])
print("Number of words with matching first and last letters: ",count)