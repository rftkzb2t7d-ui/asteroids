import sys
import pygame
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger        import log_state, log_event
from player        import Player
from asteroid      import Asteroid
from asteroidfield import AsteroidField
from shot          import Shot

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

    # Create two groups: one that holds all objects that can be updated, and one
    # that holds all objects that can be drawn:
    updatable = pygame.sprite.Group()
    drawable  = pygame.sprite.Group()

    # Create a group to hold the asteroids:
    asteroids = pygame.sprite.Group()

    # Create a group to hold shots:
    shots = pygame.sprite.Group()

    # Set container field of sprite classes:
    Player.containers        = (updatable, drawable)
    Asteroid.containers      = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable
    Shot.containers          = (shots, updatable, drawable)

    # Instantiate a player:
    player_obj = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    # Instantiate an asteroid field:
    field_obj  = AsteroidField()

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
        
        # Update objects:
        updatable.update(dt)

        # Check collision:
        for asteroid in asteroids:
            # Handle collision with player:
            if asteroid.collides_with(player_obj):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            
            # Handle collision with shots:
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()

   
        # Draw objects:
        for obj in drawable:
            obj.draw(screen)

        # Refresh the screen:
        pygame.display.flip()

        # Update time delta:
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
