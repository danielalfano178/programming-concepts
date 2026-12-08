###Lecture 11/05/26
###file i/o continued
##
###How to handle missing files
##try:
##    with open('scores.txt','r',encoding = 'utf-8') as file:
##        scores = [int(line.strip()) for line in file]
##
##    print('Score as integers:', scores)
##    if scores:
##        print('Average', sum(scores)/len(scores))
##    else:
##        print('No scores availble.')
##except ValueError:
##    print('The file contains an invalid score.')
##except FileNotFoundError:
##    print('The file could not be found.')
##
###how to handle the end of file (EOF)
##with open('scores.txt','r',encoding = 'utf-8') as file:
##    line = file.readline()
##
##    while line !="":
##        print(line.strip())
##        line = file.readline()
##
###unicode demo
##ahri = "\U0001F98A" #unicode numerical code point
##print('Ahri:',ahri) #print the fox face symbol
##print('Ahri:','\N{FOX FACE}')

#----------------------------------------

#Intro to classes
#bad class design
##class Song:
##    pass #placeholder
##
##song1 = Song() #instantiation - creates an object
##
##song1.title = 'Firestarter'
##song1.artist = 'K/DA'
##
##print(song1.title)
##print(song1.artist)

#-------------------------------------------
#better class design
class Song:
    def __init__(self, title, artist, year): #dunder method (initialization)
        self.title = title #self.title - attribute; title - parameter
        self.artist = artist
        self.year = year

    def __str__(self): #reveal any or all information about the object
        return f'{self.title} by {self.artist} ({self.year})'
    
song1 = Song('Firestarter','The Prodigy',1996) #call __init__ automatically when an object is created
print(song1) #call __str__ automatically
title_2 = input()
artist_2 = input()
year_2 = input()
song2 = Song(title_2,artist_2,year_2)
print(song2)

