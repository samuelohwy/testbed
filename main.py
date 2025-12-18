keywords = [] 
keyword_dict = {}

print("Please enter keyword(s), when finished, hit enter again.\nKeyword(s):\n")
while True:
    user_input = input("")
    if user_input == "":
        break
    keywords.append(user_input)
    keyword_dict[user_input] = [] #create a dict key using keyword entered
    
for keyword in keywords:
    filtered_words = []
    filtered_words.append(keyword) #add keyword to its own list
    
    page = requests.get("https://www.merriam-webster.com/thesaurus/" + keyword) #search for keyword on merriam webster
    soup  = BeautifulSoup(page.text, "html.parser")
    html_soup = soup.find_all(attrs={"class":"thes-list sim-list-scored"}) #find all synonyms
    html_soup_string = str(html_soup) #convert soup into string

    print(html_soup_string)