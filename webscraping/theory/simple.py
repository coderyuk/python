from bs4 import BeautifulSoup
import requests

with open("simple.html") as website:
    soup = BeautifulSoup(website, "lxml")
#
# print(soup)
# this will return us the html file
# print(soup.prettify())
# this will return as th file in good formating so that we can understand the code


# to access specific tags we can call them as attribute after the object like
# match = soup.title.text
# when adding the text this will not return us the tags and only the value within
# print(match)

# now we want to access a tag with some specific class then we need to use find method
#
# match2 = soup.find("div", class_="footer")
# # when want to seach for a specific class then we use it like this with the underscore because the class is already a attribute in python but if for some id then we can directly use ip='iphere'
#
# print(match2)

for article in soup.find_all("div", class_="article"):
    headline = article.h2.a.text
    print(headline)

# find all returns all matching tags and find just the first using a loop like this we can parse all the code for this info
