import pgzrun
import random

WIDTH = 1500
HEIGHT = 800

spaceship = Actor("spaceship", (750, 700))

score = 100

enemies = []
bullets = []

def spawn_enemy():
    enemy = Actor("enemy", (random.randint(50, WIDTH), 0))
    enemies.append(enemy)
    clock.schedule(spawn_enemy, random.randrange(1, 2))

spawn_enemy()
def draw():
    if score < 0:
        screen.blit("gameover", (0, 0))
        return

    screen.blit("space", (0, 0))
    spaceship.draw()
    for enemy in enemies:
        enemy.draw()
    screen.draw.text("Score: " + str(score), (20, 20), fontsize=40, color="white")
    for bullet in bullets:
        bullet.draw()
def on_key_down(key):
    if key == keys.SPACE:
        bullet = Actor("bullet", (spaceship.x, spaceship.y - 50))
        bullets.append(bullet)
def update():
    global score
    for bullet in bullets:
        bullet.y -= 10
        if bullet.y < 0:
            bullets.remove(bullet)
        for enemy in enemies:
            if bullet.colliderect(enemy):
                bullets.remove(bullet)
                enemies.remove(enemy)
                score += 1
    if score < 0:
        return
    if keyboard.a and spaceship.x > 30:
        spaceship.x -= 14
    if keyboard.d and spaceship.x < 1470:
        spaceship.x += 14
    for enemy in enemies:
        enemy.y += 5
        if enemy.colliderect(spaceship):
            score -= 1
            enemies.remove(enemy)
        if enemy.y >= HEIGHT:
            enemies.remove(enemy)
            score += 0
    

pgzrun.go()