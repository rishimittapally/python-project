import pgzrun
import random

WIDTH = 800
HEIGHT = 531
spiderman = Actor("spiderman.png", (random.randint (50, WIDTH-120), random.randint (50, HEIGHT-95)))
#spiderman.pos = (random.randint (50, WIDTH-120), random.randint (50, HEIGHT-95))

def on_mouse_down(pos):
    spiderman.pos = pos

def draw():
    screen.blit("spiderman_background.jpg", (0,0))
    spiderman.draw()
pgzrun.go()