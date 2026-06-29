import pygame
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state
from player import Player

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    # Initialize pygame:
    pygame.init()

    # Create a clock object and a time delta variable:
    clock = pygame.time.Clock()
    dt    = 0.0

    # Get new instance of GUI window:
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # Instantiate a player:
    player_obj = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    # Enter the game loop:
    while True:
        # Log the state:
        log_state()

        # Handle event queue:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # Fill screen with solid black:
        screen.fill("black")
        
        # Update and draw the player:
        player_obj.update(dt)
        player_obj.draw(screen)

        # Refresh the screen:
        pygame.display.flip()

        # Update time delta:
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
