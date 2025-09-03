import pygame 
from constants import *
from player import *
from asteroid import *
from asteroidfield import *
from shots import *
import random

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()    
    shots = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable                         )
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroidfield = AsteroidField()
    dt = 0
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill((0,0,0,0))
        updatable.update(dt)
        for asteroid_item in asteroids:
            if asteroid_item.collided(player):
                print("Game over!")
                return
            else:
                for shot_item in shots:
                    if asteroid_item.collided(shot_item):
                        asteroid_item.split()
                        shot_item.kill()
        
        screen.fill("black")
        
        for draw_item in drawable:
            draw_item.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60                  )/1000



if __name__ == "__main__":
    main()