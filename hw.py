import pgzrun
WIDTH = 800
HEIGHT = 800

clicks = 0
power = 1
size = 90

cost1 = 10
cost2 = 50

TITLE = "Cookie Clicker"

up1 = Rect((40, 680), (340, 80))
up2 = Rect((420, 680), (340, 80))

def draw () :
    screen.clear()
    screen.fill("white")
    screen.draw.filled_circle((400, 400), size, "brown")
    screen.draw.text("Clicks: "+str(clicks), center = (400,40), fontsize = 40, color = "black")

    screen.draw.filled_rect(up1, "lightgray")
    screen.draw.text("Upgrade 1 (+1): "+str(cost1), center = up1.center, fontsize = 22, color = "black")

    screen.draw.filled_rect(up2, "lightgray")
    screen.draw.text("Upgrade 2 (+5): "+str(cost2), center = up2.center, fontsize = 22, color = "black")

def on_mouse_down (pos) :
    global clicks, power, size, cost1, cost2
    dx = pos[0] - 400
    dy = pos[1] - 400
    if dx*dx + dy*dy <= size*size:
        clicks = clicks + power
    elif up1.collidepoint(pos) and clicks >= cost1:
        clicks = clicks - cost1
        power = power + 1
        cost1 = cost1 + 10
    elif up2.collidepoint(pos) and clicks >= cost2:
        clicks = clicks - cost2
        power = power + 5
        cost2 = cost2 + 50

pgzrun.go()