from gamelib import*
game = Game(800,600,"Hazardous Highway")

# Game Function
def car_update():
    car.draw()

    # when arrow keys or WASD are clicked, car moves
    if keys.Pressed[K_a] and car.x >= 50:
        car.x -= 5
    if keys.Pressed[K_d] and car.x <= 670:
        car.x += 5
    if keys.Pressed[K_w]:
        car.y -= 5
    if keys.Pressed[K_s]:
        car.y += 5

    if keys.Pressed[K_LEFT] and car.x >= 50:
        car.x -= 5
    if keys.Pressed[K_RIGHT] and car.x <= 670:
        car.x += 5
    if keys.Pressed[K_UP]:
        car.y -= 5
    if keys.Pressed[K_DOWN]:
        car.y += 5

    car.health = 1
        
bk = Image("images/topviewroad.png",game)
bk.resizeTo(game.width,game.height)
game.setBackground(bk)

# main images for game
cone = Image("images/cone.png",game)
cone.resizeBy(-94)
cone.y = randint(-100,0)
cone.setSpeed(2,180)

barrier = Image("images/barrier.png",game)
barrier.resizeBy(-85)
barrier.x = randint(200,600)
barrier.y = randint(-100,0)
barrier.setSpeed(2,180)

car = Image("images/car3.png",game)
car.resizeBy(-70)

collapsed_road = Animation("images/collapsedroad2.png",30,game,7050/30,1023,6)
collapsed_road.setSpeed(2,180)
collapsed_road.resizeBy(-40)
collapsed_road.x = 625

#bar
score = Shape("bar", game, game.score, 10,(0,255,0))
score.moveTo(20, 40)

f1 = Font(black, 90, black, "Times New Roman")
f2 = Font(green, 150, white, "Times New Roman")
f3 = Font(red, 150, white, "Times New Roman")
f4 = Font(white, 30, black, "Times New Roman")

play = Image("images/play.png",game)
play.resizeBy(-50)
play.y = 300

story = Image("images/story.png",game)
story.resizeBy(-50)
story.y = 500

storyText = Image("images/storyimage2.png",game)
storyText.resizeTo(game.width,game.height)
storyText.visible = False

howto = Image("images/howto.png",game)
howto.resizeBy(-50)
howto.y = 395

howtoText = Image("images/howtoimage2.png",game)
howtoText.resizeTo(game.width,game.height)
howtoText.visible = False

crash = Sound("sounds/crash.mp3",0)

cursor = Image("images/car4.png",game)
cursor.resizeBy(-89)
mouse.visible = False

# Game Start Screen
while not game.over:
    game.processInput()
    game.scrollBackground("down",3)
    game.drawText("Hazardous Highway", 50, 130, f1)

    # draws buttons
    play.draw()
    howto.draw()
    story.draw()

    # draw story text and how to text
    howtoText.draw()
    storyText.draw()

    cursor.moveTo(mouse.x,mouse.y)
    
    if cursor.collidedWith(play) and mouse.LeftClick:
        game.over = True

    if cursor.collidedWith(howto) and mouse.LeftClick:
        howtoText.visible = True

    if cursor.collidedWith(story) and mouse.LeftClick:
        storyText.visible = True

    if keys.Pressed[K_SPACE]:
        howtoText.visible = False
        storyText.visible = False
    
    game.update(30)

# Level - 1 Game Loop
game.over = False
car.health = 1
cursor.health = 1
while not game.over:
    game.processInput()
    game.scrollBackground("down",3)

    car_update()
    cone.move()
    
    cursor.moveTo(mouse.x,mouse.y)

    # when the cone exits the screen, a new cone will spawn at random coords
    if cone.y > game.height + 100:
        cone.x = randint(200,600)
        cone.y = randint(-100,0)
        game.score += 1

    if cone.collidedWith(car, "rectangle") or cone.collidedWith(cursor):
        car.health = 0
        cursor.health = 0
        crash.play()

    if game.score == 3 or car.health == 0 or cursor.health == 0:
        game.over = True

    # decreases the width of the progress bar
    score.width = 100 - game.score * 33
    score.draw()
        
    game.drawText("Level 1",20,5,f4)
    # updates the game periodically
    game.update(60)

# Level - 2 Game Loop
game.score = 0
game.over = False
while not game.over and car.health > 0 and cursor.health >0:
    game.processInput()
    game.scrollBackground("down",3)

    car_update()
    
    cone.move()
    barrier.move()
    car.draw()
    cursor.moveTo(mouse.x,mouse.y)
    
    if cone.y > game.height + 100:
        cone.x = randint(200,600)
        cone.y = randint(-100,0)
        game.score += 1

    # when the barrier exits the screen, a new barrier will spawn at random coords
    if barrier.y > game.height + 100:
        barrier.x = randint(200,600)
        barrier.y = randint(-300,0)
        game.score += 1
        
    if cone.collidedWith(car, "rectangle") or cone.collidedWith(cursor):
        car.health = 0
        crash.play()

    if barrier.collidedWith(car, "rectangle") or barrier.collidedWith(cursor):
        car.health = 0
        crash.play()

    if car.health <= 0:
        game.over = True

    if game.score == 10 or car.health == 0 or cursor.health == 0:
        game.over = True
        
    # decreases the width of the progress bar
    score.width = 100 - 100/10 * game.score
    score.draw()
        
    game.drawText("Level 2",20,5,f4)
    game.update(90)

# Level - 3 Game Loop
game.score = 0
game.over = False
while not game.over and car.health > 0 and cursor.health > 0:
    game.processInput()
    game.scrollBackground("down",3)
    barrier.move()

    collapsed_road.draw()
    car_update()

    cursor.moveTo(mouse.x,mouse.y)
    
    if barrier.y > game.height + 100:
        barrier.x = randint(200,500)
        barrier.y = randint(-300,0)
        game.score += 1

    if car.collidedWith(barrier): 
        car.health = 0
        crash.play()

    if car.collidedWith(collapsed_road, "rectangle") or cursor.collidedWith(collapsed_road, "rectangle") :
        game.score -= 1/50
        cursor.health = 0
        
    if game.score >= 12 or car.health == 0 or game.score <= -5 or cursor.health == 0:
        game.over = True

    # decreases the width of the progress bar
    score.width = 100 - 100/12 *game.score
    score.draw()

    game.drawText("Level 3",20,5,f4)
    game.update(100)

# Game End Screen
game.over = False

# Plays the music based on if you win/lose
if car.health >=1 and game.score >= 12 and cursor.health >= 1:
    game.setMusic("sounds/youwin.mp3")
else:
    game.setMusic("sounds/youlose.mp3")
game.playMusic()

# Displays the images of win/lose
while not game.over:
    game.processInput()
    game.scrollBackground("down",3)

    cursor.moveTo(mouse.x,mouse.y)

    if car.health >=1 and game.score >= 12 and cursor.health >= 1:
        game.drawText("You Win!",125,150,f2)
    else:
        game.drawText("You Lose",125,150,f3)
        
    game.update(60)
game.quit() # ends the game
