import pygame
from constants import SCREEN_WIDTH,SCREEN_HEIGHT,PLAYER_RADIUS,LINE_WIDTH
from logger import log_state
from player import *
from asteroid import *
from asteroidfield import *
def main():
    pygame.init()
    print("Starting Asteroids with pygame version: VERSION")
    print("Screen width: 1280")
    print("Screen height: 720")
    screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    asteroid_fields = pygame.sprite.Group()
    Player.containers = (updatable,drawable)
    player = Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)
    Asteroid.containers = (asteroids,updatable,drawable)
    AsteroidField.containers=(updatable)
    asteroid_field = AsteroidField()
    while True:
        log_state()
        dt = clock.tick(60)/1000
        updatable.update(dt)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        for thing in drawable:
            thing.draw(screen)
        pygame.display.flip()
    

if __name__ == "__main__":
    main()
