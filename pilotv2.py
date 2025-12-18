import requests
from bs4 import BeautifulSoup
import re
import os
from typing import List
import math
from nltk.corpus import stopwords 
from nltk.tokenize import word_tokenize 

def tokenise(text: str) -> List[str]:
    cleaned_text = re.sub(r"[^\w\s]", "", text.lower()) # Remove punctuation using regex, keeping words and numbers
    stop_words = set(stopwords.words('english')) #import stopwords from NLTK
    word_tokens = word_tokenize(cleaned_text) #tokenise text - split every word and append to a list
    filtered_text = [w for w in word_tokens if not w in stop_words] 
    filtered_text = [] 
    for w in word_tokens: 
        w.lower()
        if w not in stop_words: #append only non-stopwords to filtered text list
           filtered_text.append(w) 
    return filtered_text

corpus = [] #create an empty list to hold all the texts

texts = os.listdir("Texts") 
for text in texts: #open all text files in Texts folder
    document = open("Texts\\" + text, "r", errors='ignore') #open text file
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
    idfDict = dict.fromkeys(word_count_sum[0], 0) #initialise an empty dictionary 
    number = len(word_count_sum)
    for i in range(number): #for every document
        for word in word_count_sum[i]:
            if word_count_sum[i][word] != 0: #count number of documents containing word
                idfDict[word] += 1
    for word in idfDict:
        df = idfDict[word]
        idfDict[word] = math.log10(number/(df+1)) #log(base 10) of number of documents divided by number of documents containing word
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

ranking_list = tfidf(word_count_sum, totfreq, invdocfreq)

print(ranking_list)
print()

keywords = [] 
keyword_dict = {} #list of all keywords and their respective synonyms

print("Please enter keyword(s), when finished, hit enter again.\nKeyword(s):\n")
while True:
    user_input = input("")
    if user_input == "":
        break
    user_inputs = user_input.split()
    for user_input in user_inputs:
        keywords.append(user_input)
        keyword_dict[user_input] = [user_input] #create a dict key using keyword entered
    
for keyword in keywords:
    filtered_words = []
    filtered_words.append(keyword) #add keyword to its own list
    
    page = requests.get("https://www.merriam-webster.com/thesaurus/" + keyword) #search for keyword on merriam webster
    soup  = BeautifulSoup(page.text, "html.parser")
    html_soup = soup.find_all(attrs={"class":"vg"}) #find all synonyms
    html_soup_string = str(html_soup) #convert soup into string
    extraction_1 = r'<div class="thes-list-content synonyms_list" id="sim-list-scored-content-\d+-\d+">' #regex of synonyms in html text

    extracted_entries = re.split(extraction_1, html_soup_string) #create a list of all the thesaurus entries for a word (a list of a list)
    filter = r'<span class="syl">(.*?)</span>' #regex of synonyms in html text

    filtered_entries = []

    for entry in extracted_entries: #for each entry
        unfiltered_entries = re.findall(filter, entry) #filter out junk to get a list of synonyms per entry
        filtered_synonym_list = []
        for unfiltered_word in unfiltered_entries: #for each word in each entry
            filtered_word = re.sub('<span class="sylbreak">-', '', unfiltered_word) #further filter out junk
            filtered_synonym_list.append(filtered_word) #add it to a new filtered list of words
        filtered_entries.append(filtered_synonym_list) #this new list will now be the filtered entry

    for entry in filtered_entries: #in each entry
        if entry != [] and len(entry) >=5:
            for i in range(3):
                keyword_dict[keyword].append(entry[i]) #append only first three synonyms to the keyword dictionary
        else:
            for i in range(len(entry)):
                keyword_dict[keyword].append(entry[i])

total_synonyms = []
for dictionary in keyword_dict: #unpack all the synonyms into a single list, the dictionary for keywords is kept in case it is ever needed
    for synonym in keyword_dict[dictionary]:
        total_synonyms.append(synonym)

print(total_synonyms)
number = len(word_count_sum)
tf_idf_scores = []
best_document_index = 0
best_tf_idf = 0
for i in range(number):
    document_tf_idf_score_for_querry = 0
    for synonym in total_synonyms:
        if synonym not in total_tokenised_corpus:
            continue
        word_index = ranking_list[i][synonym]
        document_tf_idf_score_for_querry += word_index
    tf_idf_scores.append(document_tf_idf_score_for_querry)
    if document_tf_idf_score_for_querry > best_tf_idf:
        best_tf_idf = document_tf_idf_score_for_querry
        best_document_index = i

print("Result for query: " + "Document number " + str(best_document_index + 1))

