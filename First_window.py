import pygame
import sys

# Initialize pygame
pygame.init()

# Set up the window
window_width = 800
window_height = 600
screen = pygame.display.set_mode((window_width, window_height))
pygame.display.set_caption("AyukNyamndi Game Window")

# Colors
BACKGROUND_COLOR = (30, 30, 50)
TEXT_COLOR = (255, 215, 0)
SPRITE_COLOR = (255, 105, 180)

# Create a simple sprite (a pink circle)
sprite_radius = 50
sprite_x = window_width // 2
sprite_y = window_height // 2

# Font for text
font = pygame.font.SysFont(None, 48)
small_font = pygame.font.SysFont(None, 36)

# Main game loop
running = True
clock = pygame.time.Clock()

while running:
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    # Fill the background
    screen.fill(BACKGROUND_COLOR)
    
    # Draw the sprite (pink circle)
    pygame.draw.circle(screen, SPRITE_COLOR, (sprite_x, sprite_y), sprite_radius)
    
    # Draw a border around the sprite
    pygame.draw.circle(screen, (255, 255, 255), (sprite_x, sprite_y), sprite_radius, 3)
    
    # Draw name text
    name_text = font.render("AyukNyamndi", True, TEXT_COLOR)
    screen.blit(name_text, (window_width // 2 - name_text.get_width() // 2, 50))
    
    # Draw instructions
    instruction_text = small_font.render("Close the window to exit", True, (200, 200, 200))
    screen.blit(instruction_text, (window_width // 2 - instruction_text.get_width() // 2, window_height - 50))
    
    # Update the display
    pygame.display.flip()
    
    # Control the frame rate
    clock.tick(60)

# Clean up and exit
pygame.quit()
sys.exit()
