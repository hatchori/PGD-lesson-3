import pgzrun, random
WIDTH = 1280
HEIGHT = 1280

points = 0

TITLE = "Shoot the Aliens"

message = "Objective: Shoot the Aliens"

alien = Actor('alien2.png')
alien.pos = 50,100

def draw () :
    screen.clear()
    screen.blit('spaceship', (0,0))
    alien.draw()
    screen.draw.text(message, center = (640,20), fontsize = 30, color = "black")
    screen.draw.text("Points: "+str(points), center = (640,40), fontsize = 30, color = "black")

def movealien () :
    alien.x = random.randint(100,1000)
    alien.y = random.randint(100,1000)

def on_mouse_down (pos) :
    print("Hi!")
    global message,points
    if alien.collidepoint(pos):
        message = "Good job!"
        points = points+10
        movealien()

    else :
        message = "Try again!"

movealien()
pgzrun.go()