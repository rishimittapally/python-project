import pgzrun
import random

WIDTH = 800
HEIGHT = 531
spiderman = Actor("spiderman.png", (random.randint (50, WIDTH-120), random.randint (50, HEIGHT-95)))

score = 0


def on_mouse_down(pos):
    global score
    if spiderman.collidepoint(pos):
        spiderman.x = random.randint (50, WIDTH-120)
        spiderman.y = random.randint (50, HEIGHT-95)
        score += 1

    else:
        score -= 1


def draw():
    screen.blit("spiderman_background.jpg", (0,0))
    spiderman.draw()

    screen.draw.text("score: " + str(score), (10, 10), fontsize=30, color="skyblue")
pgzrun.go()