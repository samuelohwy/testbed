import requests
from bs4 import BeautifulSoup
import re

keywords = [] 
keyword_dict = {}

print("Please enter keyword(s), when finished, hit enter again.\nKeyword(s):\n")
while True:
    user_input = input("")
    if user_input == "":
        break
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
        if entry != []:
            keyword_dict[keyword].append(entry[0]) #append only first synonym to the keyword dictionary

print(keyword_dict)
