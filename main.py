from constants import SCREEN_WIDTH, SCREEN_HEIGHT

import pygame
from logger import log_state
from player import Player


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    clock = pygame.time.Clock()
    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)

    while (True):
        log_state()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return  #closes the windows when 'X' is clicked
        
        screen.fill("black")

        player.update(dt)
        player.draw(screen)

        pygame.display.flip() #always call last
        dt = clock.tick(60) / 1000  #saving time between frames

if __name__ == "__main__":
    main()
