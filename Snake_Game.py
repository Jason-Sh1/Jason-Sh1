'''
Name: Jason Shi
Version 1 Date: May 28, 2023
Project Description:
Clicking run, the program displays a google search. Clicking the snake search
displays the game the user can play. Clicking the instructions leads to the
instructions to the game. There is a return button and X button that lets the
user return to the home screen.
Instructions:
Click the snake or instructions search to move to different screens. Snake leads
to the popular snake google game. The instructions screen talks about how the 
snake game works. In the snake game, use the arrow keys to move the snake and
collect apples. Collecting the apples increases the user's score and makes the
snake's tail longer. Clicking the return buttons and the X button returns the
user back to the home screen.

Version 2 Date: May 30, 2023
Peer Name: Dat Le
Peer Feedback and Changes: Instead of constantly changing the keys to move the
snake around the map. Now the snake automatically moves and clicking the keys
only changes the direction of the snake. This change made the game more similar
to the actual snake game. I also changed the size of the snake to make the tail
connected to the head when it changed directions. I also added different shades
of green to my snake game to make it look more similar to the actual one. Dat
helped me fix how my events created objects, and now they only change the
visibility.

Version 3 Date: May 31, 2023
Teacher Feedback Changes: I organized my code by separating functions and
events. I fixed a spelling error with one of my comments. I made sure to fix my
design sheet by adding better detail to my design sheet and reflection. I made
sure to not create objects in events

Last modified date: May 31, 2023
Rubric Item:
shape object: 75
group: 115
list: 237
function: 264
custom property: 224
loop: 276
motion: 348
and/or/not used: 267
events change properties: 384
opening screen: 145
navigation: 325
'''

#global variables
app.time = 0
app.stepsPerSecond = 2

#pictures
app.googleMicrophone = 'cmu://444776/22118554/microphone.JPG'
app.googleSearchHistory = 'cmu://444776/22180107/googlesearchhistory.JPG'
app.googleTrendingSearches = 'cmu://444776/22180971/trendingsearches.JPG'
app.apple = 'cmu://444776/22602161/applebetter.jpg'

#objects
#instruction screen objects
mic = Image(app.googleMicrophone, 350, 190, width = 15, height = 20)

snakeHistory = Image(app.googleSearchHistory, 45, 212, width = 15, height = 15)

instructionsHistory = Image(app.googleSearchHistory, 45, 245, width = 15, height = 15)

trendingSearches = Image(app.googleTrendingSearches, 45, 260, width = 15, height = 15)

trendingSearches1 = Image(app.googleTrendingSearches, 45, 260, width = 15, height = 15)

trendingSearches2 = Image(app.googleTrendingSearches, 45, 260, width = 15, height = 15)

blinker = Line(71, 183, 71, 200, lineWidth = 1)

snakeHovering = Rect(37, 208, 327, 26, fill = 'white', opacity = 0)

instructionsHovering = Rect(37, 234, 327, 26, fill = 'white', opacity = 0)

instructionsButton = Label("Instructions", 100, 245)

snakeButton = Label("Snake", 87, 220)

#snake game objects
pointsCounter = Label(0, 90, 30, fill = 'white', size = 25)

#object properties
trendingSearches.centerX = 53
trendingSearches1.centerX = 53
trendingSearches2.centerX = 53
trendingSearches.centerY = 270
trendingSearches1.centerY = 295
trendingSearches2.centerY = 320
instructionsHistory.centerX = 53
instructionsHistory.centerY = 245
snakeHistory.centerX = 53
snakeHistory.centerY = 220
mic.centerX = 350
mic.centerY = 190

#snake screen counter
pointsCounter.visible = False

#groups
#google sign
google = Group(
    Label('G', 119, 118, fill = 'dodgerBlue', size = 55),
    Label('o', 154, 123, fill = 'red', size = 55),
    Label('o', 182, 123, fill = 'orange', size = 55),
    Label('g', 210, 123, fill = 'dodgerBlue', size = 55),
    Label('l', 230, 117, fill = 'green', size = 55),
    Label('e', 250, 123, fill = 'red', size = 55)
    )

#google search bar
searchBar = Group(
    Arc(50, 190, 30, 30, 270, 90, fill = 'white', border = 'grey'),
    Arc(350, 190, 30, 30, 0, 90, fill = 'white', border = 'grey'),
    Arc(50, 320, 30, 30, 180, 90, fill = 'white', border = 'grey'),
    Arc(350, 320, 30, 30, 90, 90, fill = 'white', border = 'grey'),
    Line(50, 176, 350, 176, fill = 'gray'),
    Line(50, 334, 350, 334, fill = 'grey'),
    Line(36, 190, 36, 320, fill = 'grey'),
    Line(364, 190, 364, 320, fill = 'grey'),
    Line(50, 177, 50, 190, fill = 'white', lineWidth = 4),
    Line(37, 190, 50, 190, fill = 'white', lineWidth = 4),
    Line(350, 177, 350, 190, fill = 'white', lineWidth = 4),
    Line(363, 190, 350, 190, fill = 'white', lineWidth = 4),
    Line(37, 320, 50, 320, fill = 'white', lineWidth = 4),
    Line(50, 333, 50, 320, fill = 'white', lineWidth = 4),
    Line(350, 333, 350, 320, fill = 'white', lineWidth = 4),
    Line(363, 320, 350, 320, fill = 'white', lineWidth = 4),
    Circle(50, 190, 5, fill = 'grey'),
    Circle(50, 190, 3, fill = 'white'),
    Line(53, 193, 58, 198, fill = 'grey'),
    )

#search bar word hints
homeScreenHint = Group(
    Label("Click", 83, 270),
    Label("The", 80, 295),
    Label("Words", 88, 320)
    )

#group of the whole home screen 
homeScreen = Group(
    Rect(0, 0, 400, 400, fill = 'white'),
    google,
    searchBar,
    homeScreenHint,
    mic,
    snakeHistory,
    instructionsHistory,
    trendingSearches,
    trendingSearches1,
    trendingSearches2,
    blinker,
    instructionsButton,
    snakeButton,
    snakeHovering,
    instructionsHovering
    )

#instructions screen
instructions = Group(
    Rect(0, 0, 400, 400, fill = 'white'),
    Label('Instructions!', 200, 75, size = 50),
    Label('Use the arrow keys to move the Snake', 200, 120, size = 20),
    Label('Eat apples to increase Snake size', 200, 160, size = 20),
    Label('You can collect infinite apples', 200, 200, size = 20),
    Label('Hitting the border results in losing', 200, 240, size = 20),
    Label('Score = apples collected', 200, 280, size = 20),
    Label('Try to collect as many apples as you can', 200, 320, size = 20)
    )

#return button
returnButton = Group(
    Oval(200, 365, 90, 50, fill = 'green', border = 'black', borderWidth = 3),
    Label('Return', 200, 365, bold = True, size = 20)
    )

#game over screen
gameOver = Group(
    Rect(20, 60, 360, 325),
    Label("You Died!", 200, 180, fill = 'white', size = 40),
    Label("Click Run and Try Again!", 200, 260, fill = 'white', size = 30)
    )

#snake
snake = Group(
    Rect(120, 210, 40, 40, fill = 'royalBlue'),
    Rect(135, 210, 10, 15, fill = 'white'),
    Rect(135, 235, 10, 15, fill = 'white'),
    Rect(140, 213, 5, 7, fill = 'black'),
    Rect(140, 238, 5, 7, fill = 'black'),
    Line(155, 217, 157, 220, fill = 'mediumBlue'),
    Line(155, 243, 157, 240, fill = 'mediumBlue')
    )

#apple
apple = Group(
    Rect(245, 215, 30, 30, fill = 'crimson'),
    Line(259, 215, 261, 210)
    )

#x button
x = Group(
    Line(340, 15, 360, 40, fill = 'white', lineWidth = 3),
    Line(360, 15, 340, 40, fill = 'white', lineWidth = 3)
    )
    
mapGrid = Group(
    Rect(0, 0, 400, 400, fill = 'forestGreen'),
    Rect(0,0,400, 60, fill = 'darkGreen'),
    Rect(40, 90, 320, 280, fill = 'lime', opacity = 8),
    Image('cmu://444776/22602161/applebetter.jpg', 30, 10, width = 40, height = 40),
    Image('cmu://444776/22602917/volume+icon.png', 290, 15, width = 35, height = 25),
    )

#group properties
#snake game group properties
x.visible = False
snake.visible = False
apple.visible = False
snake.xDir = 0
snake.yDir = 0
gameOver.visible = False
mapGrid.visible = False
 
#instructions screen group properties
instructions.visible = False
returnButton.visible = False

#google screen group properties
google.centerX = 200

#lists
tail = [
        Rect(snake.centerX, snake.centerY, 40, 40, fill = None, align = 'center')
        ]

#functions
def moveTail():
    #code for the snakes movement
    apple.toFront()
    snake.toFront()
    x.toFront()
    pointsCounter.toFront()
    tail[len(tail)-1].centerX = snake.centerX
    tail[len(tail)-1].centerY = snake.centerY
    for i in range(len(tail)):
        if i+1 != len(tail):
            shape1 = tail[i]
            shape2 = tail[i+1]
            shape1.centerX = shape2.centerX
            shape1.centerY = shape2.centerY
            
    #when the snake hits an apple, it gets longer and increases the score
    if snake.hitsShape(apple) == True:
        apple.left = randrange(40,360,40)
        apple.top = randrange(90,370,40)
        tail.append(Rect(snake.centerX, snake.centerY, 40, 40, fill = 'royalBlue', align = 'center'))
        pointsCounter.value += 1
        
def boundaries():
    #when the snake hits the edges of the map, the game is over
    apple.visible = True
    if snake.centerX > 360 or snake.centerX < 40 or snake.centerY > 370 or snake.centerY < 90:
        snake.visible = False
        apple.visible = False
        gameOver.visible = True
        gameOver.toFront()
        app.stop()

def createMap():
    #creates the snake game grid
    for row in range(8):
        for col in range(7):
            if row % 2 == 0:
                if col % 2 == 0:
                    color = rgb(169, 215, 81)
                else:
                    color = rgb(162, 208, 74)
            else:
                if col % 2 == 1:
                    color = rgb(169, 215, 81)
                else:
                    color = rgb(162, 208, 74)
            grid = Rect(40 + 40 * row, 90 + 40 * col, 40, 40, fill = color)
            mapGrid.add(grid)

def blinkingBlinker():
    #makes the blinker on the search bar
    if app.time == 0:
        blinker.visible = False
        app.time += 1
    else:
        blinker.visible = True
        app.time -= 1
        
def hoveringSearch(mouseX, mouseY):
    #hovering over the search results creates a shadow
    if homeScreen.visible == True:
        if snakeHovering.hits(mouseX, mouseY):
            snakeHovering.fill = 'gray'
            snakeHovering.toFront()
            snakeHovering.opacity = 25
        else:
            snakeHovering.fill = 'white'
            snakeHovering.opacity = 0
    if homeScreen.visible == True:
        if instructionsHovering.hits(mouseX, mouseY):
            instructionsHovering.fill = 'gray'
            instructionsHovering.toFront()
            instructionsHovering.opacity = 25
        else:
            instructionsHovering.fill = 'white'
            instructionsHovering.opacity = 0
    
def toInstructionsScreen(mouseX, mouseY):
    #moving from the home screen to the instructions screen and back
    if instructionsHovering.hits(mouseX, mouseY):
        homeScreen.visible = False
        instructions.visible = True
        returnButton.visible = True
    if returnButton.hits(mouseX, mouseY) and instructions.visible == True:
        instructions.visible = False
        returnButton.visible = False
        homeScreen.visible = True
        
def toSnakeGame(mouseX, mouseY):
    #moving from the home screen to the snake game and back
    if snakeHovering.hits(mouseX, mouseY):
        homeScreen.visible = False
        instructions.visible = False
        returnButton.visible = False
        mapGrid.visible = True
        pointsCounter.visible = True
        x.visible = True
    if x.hits(mouseX, mouseY):
        homeScreen.visible = True
        homeScreen.toFront()
        instructions.visible = False
        returnButton.visible = False

#events
def onKeyPress(key):
    #clicking the arrow keys moves the snake in different ways
    if (key == 'up'):
        snake.xDir = 0
        snake.yDir = -1
        if snake.rotateAngle != 270:
            snake.rotateAngle = 270
    if (key == 'left'):
        snake.yDir = 0
        snake.xDir = -1
        if snake.rotateAngle != 180:
            snake.rotateAngle = 180
    if (key == 'down'):
        snake.xDir = 0
        snake.yDir = 1
        if snake.rotateAngle != 90:
            snake.rotateAngle = 90
    if (key == 'right'):
        snake.yDir = 0
        snake.xDir = 1
        if snake.rotateAngle != 0:    
            snake.rotateAngle = 0
        
def onMouseMove(mouseX, mouseY):
    #moving the mouse to the position of the search highlights the search
    hoveringSearch(mouseX, mouseY)

def onMousePress(mouseX, mouseY):
    #clicking the search results moves to the different screens
    toSnakeGame(mouseX, mouseY)
    toInstructionsScreen(mouseX, mouseY)
    
def onStep():
    #makes it so the blinker keeps on blinking
    if homeScreen.visible == True:
        blinkingBlinker()
        
    #snake game functions to keep on running
    if homeScreen.visible == False and instructions.visible == False:
            snake.visible = True
            apple.visible = True
            apple.toFront()
            moveTail()
            snake.centerX += 40 * snake.xDir
            snake.centerY += 40 * snake.yDir
            boundaries()

#main
createMap()