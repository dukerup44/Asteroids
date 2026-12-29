import pygame
from constants import *
from logger import log_state
from player import Player
from asteroid import Asteroid
from asteroid_field import AsteroidField
from logger import log_event
import sys
from shot import Shot

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    #tracking in game time
    clock = pygame.time.Clock()
    dt = 0.0
    #Groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    #Containers
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (updatable, drawable, shots)

    #Create Player
    player_ship = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2,)
    asteroid_field = AsteroidField()

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        screen.fill("black")
        player_ship.draw(screen)
        #Frame Rate 
        dt = clock.tick(60) / 1000
        
        updatable.update(dt)

        for a in asteroids:
            if a.collides_with(player_ship):
                log_event("player_hit")
                print("Game Over!")
                sys.exit()

            for shot in shots:
                if a.collides_with(shot):
                    log_event("asteroid_shot")
                    pygame.sprite.Sprite.kill(a)
                    pygame.sprite.Sprite.kill(shot)

        for drawing in drawable:
            drawing.draw(screen)

        #needs to be at the bottom
        pygame.display.flip()

if __name__ == "__main__":
    main()
