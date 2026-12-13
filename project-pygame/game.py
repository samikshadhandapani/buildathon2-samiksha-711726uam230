"""
My Buildathon 2 project (Pygame)
TODO: change this line to your game's name

Run (terminal inside the project-pygame folder):
    python game.py

This boilerplate already works: a start screen, a player you move with the arrow keys,
and a game-over screen. Fill in the TODOs to turn it into YOUR game.

Game states:  "start"  ->  SPACE  ->  "playing"  ->  (your rule)  ->  "game_over"  ->  SPACE  ->  "playing"
"""

import pygame
import random

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Space Shooter")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

player = pygame.Rect(375, 520, 50, 40)
bullets = []
rocks = []
explosions = []
score = 0
wave = 1
running = True
game_over = False

def create_rocks():
    for i in range(5 + wave * 2):
        rocks.append(pygame.Rect(
            random.randint(0, 760), random.randint(-500, -30), 35, 35))

create_rocks()

while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not game_over:
                bullets.append(pygame.Rect(player.centerx, player.top, 6, 15))
            if event.key == pygame.K_r and game_over:
                score, wave = 0, 1
                bullets.clear()
                rocks.clear()
                explosions.clear()
                player.center = (400, 540)
                game_over = False
                create_rocks()

    if not game_over:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player.left > 0:
            player.x -= 6
        if keys[pygame.K_RIGHT] and player.right < 800:
            player.x += 6
        if keys[pygame.K_UP] and player.top > 0:
            player.y -= 6
        if keys[pygame.K_DOWN] and player.bottom < 600:
            player.y += 6

        for b in bullets[:]:
            b.y -= 9
            if b.bottom < 0:
                bullets.remove(b)

        for r in rocks[:]:
            r.y += 3 + wave
            if r.colliderect(player):
                game_over = True
            elif r.top > 600:
                rocks.remove(r)

        for b in bullets[:]:
            for r in rocks[:]:
                if b.colliderect(r):
                    bullets.remove(b)
                    rocks.remove(r)
                    score += 10
                    explosions.append([r.centerx, r.centery, 15])
                    break

        for e in explosions[:]:
            e[2] -= 1
            if e[2] <= 0:
                explosions.remove(e)

        if not rocks:
            wave += 1
            create_rocks()

    screen.fill((15, 15, 40))

    pygame.draw.polygon(screen, (50, 150, 255), [
        (player.centerx, player.top),
        (player.left, player.bottom),
        (player.right, player.bottom)])

    for b in bullets:
        pygame.draw.rect(screen, (255, 255, 0), b)

    for r in rocks:
        pygame.draw.ellipse(screen, (255, 70, 70), r)

    for e in explosions:
        pygame.draw.circle(screen, (255, 150, 0), e[:2], e[2])

    screen.blit(font.render(f"Score: {score}", True, (255,255,255)), (20,20))
    screen.blit(font.render(f"Wave: {wave}", True, (255,255,0)), (680,20))

    if game_over:
        screen.blit(font.render("GAME OVER - Press R", True, (255,70,70)), (250,280))

    pygame.display.flip()

pygame.quit()

