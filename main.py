import pygame
from constants import *
from logger import log_state

def main():
    pygame.init()

    print(f"Starting Asteroids with pygame version: VERSION")
    print(f"Screen width: {SCREEN_WIDTH}"); 
    print(f"Screen height: {SCREEN_HEIGHT}"); 
    
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    while 1 == 1:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        log_state()
        screen.fill("black")
        pygame.display.flip()

if __name__ == "__main__":
    main()
