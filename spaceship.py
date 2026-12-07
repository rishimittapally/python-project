import pgzrun
import random

WIDTH = 800
HEIGHT = 600

spaceship = Actor("spaceship", (400, 500))

score = 0
lifes = 15
 
enemies = []
bullets = []

def spawn_enemy():
    enemy = Actor("enemy", (random.randint(50, WIDTH - 50), 0))
    enemies.append(enemy)
    clock.schedule(spawn_enemy, random.randint(1, 2))

spawn_enemy()

def draw():
    if lifes <= 0:
        screen.fill("black")
        # Draw text that says "GAME OVER" instead of looking for an image file
        screen.draw.text("GAME OVER", center=(WIDTH / 2, HEIGHT / 2 - 20), fontsize=60, color="red")
        screen.draw.text("Final Score: " + str(score), center=(WIDTH / 2, HEIGHT / 2 + 30), fontsize=35, color="white")
        return

    screen.blit("space", (0, 0))
    spaceship.draw()
    for enemy in enemies:
        enemy.draw()
    screen.draw.text("Score: " + str(score), (20, 20), fontsize=30, color="white")
    screen.draw.text("Lives: " + str(lifes), (20, 50), fontsize=30, color="white")
    for bullet in bullets:
        bullet.draw()

def on_key_down(key):
    if key == keys.SPACE:
        bullet = Actor("bullet", (spaceship.x, spaceship.y - 30))
        bullets.append(bullet)

def update():
    global score, lifes
    
    if lifes <= 0:
        return

    for bullet in bullets[:]:
        bullet.y -= 10
        if bullet.y < 0:
            bullets.remove(bullet)
            continue
        for enemy in enemies[:]:
            if bullet.colliderect(enemy):
                if bullet in bullets:
                    bullets.remove(bullet)
                if enemy in enemies:
                    enemies.remove(enemy)
                score += 1
                
    if keyboard.a and spaceship.x > 30:
        spaceship.x -= 10
    if keyboard.d and spaceship.x < WIDTH - 30:
        spaceship.x += 10

    for enemy in enemies[:]:
        enemy.y += 3
        if enemy.colliderect(spaceship):
            lifes -= 1
            enemies.remove(enemy)
        elif enemy.y >= HEIGHT:
            enemies.remove(enemy)

pgzrun.go()