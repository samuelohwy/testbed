import os
from typing import List
import re
import math

def tokenise(text: str) -> List[str]:
    cleaned_text = re.sub(r"[^\w\s]", "", text) # Remove punctuation using regex, keeping words and numbers
    #use NLTK here for SWR
    tokens = cleaned_text.lower().split() # Split the cleaned text into words
    return tokens

corpus = [] #create an empty list to hold all the texts

texts = os.listdir("Texts") 
for text in texts: #open all text files in Texts folder
    document = open("Texts\\" + text, "r") #open text file
    document_string = document.read() #convert text file to string
    corpus.append(document_string) #add each text file to the corpus
    document.close()

tokenised_corpus = [] #initialise an empty corpus
total_tokenised_corpus = set #initialise total_corpus as an empty set

for document in corpus: #for every text in corpus
    tokens = tokenise(document)
    tokenised_corpus.append(tokens) #tokenise every text, and append the list of all words found in that text, to tokenised_corpus
    total_tokenised_corpus = total_tokenised_corpus.union(set(tokens)) #find the union of all the tokenised texts (duplicates automatically removed)


word_count_sum = [] #this will contain the dictionaries for every text
word_count_individual = {} #this will be the template for every total frequency score for every text

for word in total_tokenised_corpus:
    word_count_individual[word] = 0 #initialise every word count to 0

for text in tokenised_corpus:
    word_count = dict.fromkeys(word_count_individual, 0) #create a copy of word_count_individual
    for word in text: #populate dictionary with word counts
        word_count[word] += 1
    word_count_sum.append(word_count) #append dictionary to list of dictionaries in word_count_sum

#total frequency

def tf(tokenised_corpus, word_count_sum):
    tfDictlist = []
    total_documents = len(tokenised_corpus) #number of texts
    for i in range(total_documents): #for each text
        tfDict = {} #initialise an empty dict
        corpus_count = len(tokenised_corpus[i]) #total number of words in the text
        for word in word_count_sum[i]:
            number = word_count_sum[i][word] #get the total frequency of every word in this text
            if number != 0:
                tfDict[word] = number/float(corpus_count) #calculate total frequency score
            else:
                tfDict[word] = 0/float(corpus_count) #this is incase a word does not appear in a text at all, still need to assign that word a value
        tfDictlist.append(tfDict) #append the modified dicts to the list
    return tfDictlist

#inverse document frequency
def idf(word_count_sum):
    idfDict = {}
    idfDict = dict.fromkeys(word_count_sum[0], 0)
    number = len(word_count_sum)
    for i in range(number):
        for word in word_count_sum[i]:
            if word_count_sum[i][word] != 0:
                idfDict[word] += 1
    for word in idfDict:
        df = idfDict[word]
        idfDict[word] = math.log10(number/(df+1))
    return idfDict

totfreq = tf(tokenised_corpus, word_count_sum)
invdocfreq = idf(word_count_sum)

def tfidf(word_count_sum, totfreq, invdocfreq):
    number = len(word_count_sum)
    tfidfdictlist = []
    for i in range(number):
        tfidfDict = {}
        for word in totfreq[i]:
            tfidfDict[word] = totfreq[i][word] * invdocfreq[word]
        tfidfdictlist.append(tfidfDict)
    return tfidfdictlist

print(tfidf(word_count_sum, totfreq, invdocfreq))