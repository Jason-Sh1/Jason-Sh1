'''
Author: Jason Shi
Creation Date: 3/16/23
Last Modified: 3/20/23
Project Description:
The program allows the user to type in words that they see in the word search.
Typing in the right words adds the word that was typed in a found words list
under the word search. After finding all 5 words the program does not ask for
anymore words. 
Instructions:
Click run to type in words that you see in the grid that show up vertically or
horizontally. After finding all 5 words you have completed the word search.
Credits: Dat Le, Kirubel Tamrat
Updates: Dat Le suggested I use a for loop for the grid of mixed of letters and
helped me create it. Kirubel Tamrat helped me with the formatting and spacing of
the shapes and labels.
Rubric Item:
String List: 67
app.getTextInput: 73
String Helper variable: 68
append(): 77
Function Return: 80
For Loop: 56
While Loop: 72
'''

#objects
#border of the grid
border = Rect(50, 50, 300, 250, fill = None, borderWidth = 3, border='black')
#title of found words
foundWordsTitle = Label('FOUND:', 75, 310, fill = 'goldenRod')
#game title
title = Label('Word Search!', 200, 25, size = 30)
#start button
startButton = Rect(150, 330, 100, 50, fill = 'green', borderWidth = 3, border='black')
startButtonLabel = Label('Start', 200, 355, size = 30)

#functions
#creates the grids for each letter
def createGrid():
    #makes a grid for the scrambled letters in the word search
    for x in range(50, 326, 50):
        for y in range(50, 276, 50):
            Rect(x, y, 50, 50, fill = None, borderWidth = 1, border='black')

def createPuzzle():
    #puts each letter of the scrambled letters in their places
    letterList = [
    'BCEUAH', 
    'BAVASP',
    'ERLCKB',
    'FTIHAI',
    'EACERR'
    ]
    i=0
    for row in letterList:
        y=75 + (50*i)
        u=0
        for letter in row:
            x=75 + (50*u)
            Label(letter, x, y, size = 30)
            u+=1    
        i+=1

def wordSearch():
    #typing in the correct word shows the word on the screen
    wordBank = ['ACE', 'ART', 'CAR', 'ASK', 'HIT']
    hint = '5 WORDS, 3 LETTER WORDS ONLY'
    found = [ ]
    foundLabels = [ ]
    tries = 0
    while len(found) < len(wordBank) and tries < 5:
        words = app.getTextInput('(HINT: ' + hint + ')')
        if words is not None:
            words = words.upper()
            if words in wordBank and words not in found:
                found.append(words)
                foundLabels.append(Label(words, 75+ len(found)*50, 310, fill = 'goldenRod'))
        tries += 1
    return len(found) == len(wordBank)

def winScreen():
    #if the number of items in the found list is equal to the number of items in
    #the wordBank list then it returns true creating a winning screen.
    if wordSearch() == True:
        Star(200, 185, 150, 5, fill = 'yellow', borderWidth = 3, border = 'black')
        Label('You Win!', 200, 175, size = 30, fill = 'green')
    app.stop()
    
#main
createGrid()
createPuzzle()

#events
def onMousePress(mouseX, mouseY):
    #clicking the start button allows the user to start typing words they find
    if startButton.hits(mouseX, mouseY):
        winScreen()