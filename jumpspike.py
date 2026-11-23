import pgzrun
import random

WIDTH = 1067
HEIGHT = 600

ninja = Actor("ninja.png", (550, 500))
coin = Actor("coin.png", (random.randint(50, 1000), 0))
spike = Actor("spike.png", (random.randint(50, 1000), 0))

score = 8

def draw():
    if score <0:
        screen.blit("gameover.jpeg", (0, 0))
        return
    screen.blit("background.jpg", (0, 0))
    ninja.draw()
    coin.draw()
    spike.draw()
    screen.draw.text("Score: " + str (score), (20, 20), fontsize = 40, color = "white")
    

    
def update():
    global score
    if score < 0:
        return
    if keyboard.a and ninja.x > 30:
        ninja.x -= 7
    if keyboard.d and ninja.x < 1030:
        ninja.x += 7
    coin.y += 5
    spike.y += 5
    if coin.colliderect(ninja):
        score += 1
        coin.pos = (random.randint(50, 1000), 0)
    if coin.y == 600:
        coin.pos = (random.randint(50, 1000), 0)
        score -= 1
    if spike.colliderect(ninja):
        score -= 1
        spike.pos = (random.randint(50, 1000), 0)
    if spike.y == 600:
        spike.pos = (random.randint(50, 1000), 0)
    

pgzrun.go()