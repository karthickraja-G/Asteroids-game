import sys

import pygame
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state,log_event  
from player import Player

def main():
    pygame.init()
    screen= pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    updatable: pygame.sprite.Groupble=pygame.sprite.Group()
    drawable: pygame.sprite.Grouple=pygame.sprite.Group()
    asteroids: pygame.sprite.Groupids = pygame.sprite.Group()
    shots: pygame.sprite.Group=pygame.sprite.Group() 

    Asteroid.containers=(asteroids,updatable,drawable)
    AsteroidField.containers =updatable 
    Player.containers=(updatable,drawable)
    
    Shot.containers=(shots,updatable,drawable)

    asteroid_field=AsteroidField()
    

    player=Player(SCREEN_WIDTH / 2,SCREEN_HEIGHT / 2)
    clock = pygame.time.Clock() 
    dt = 0.0

    while True:

        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return 
        updatable.update(dt)
        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")

                print("Game over")
                sys.exit()

            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()


        screen.fill("black")
    
        for sprite in drawable:
            sprite.draw(screen)
        pygame.display.flip()
        dt=clock.tick(60)/1000
    



if __name__ == "__main__":
    main() 
