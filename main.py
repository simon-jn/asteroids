import pygame
import sys

from logger import log_state, log_event
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    asteroidfield = AsteroidField()

    Player.containers = (updatable, drawable)
    player = Player(x=SCREEN_WIDTH/2, y = SCREEN_HEIGHT/2)

    Shot.containers = (shots, updatable, drawable)




    # Game Loop
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        log_state()

        updatable.update(dt)
        player.cooldown -= dt

        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                print('Game Over!')
                sys.exit(0)
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event('asteroid_shot')
                    asteroid.split()
                    shot.kill()


        screen.fill("black")

        for obj in drawable:
            obj.draw(screen)


        pygame.display.flip()
        dt = clock.tick(60)/1000

    


if __name__ == "__main__":
    main()
