# import pygame
# import sys

# # Initialize Pygame
# pygame.init()

# # Set up the display
# WIDTH, HEIGHT = 800, 600
# screen = pygame.display.set_mode((WIDTH, HEIGHT))
# pygame.display.set_caption("Basic Pygame Window")

# # Set up the clock for controlling the frame rate
# clock = pygame.time.Clock()

# # Main game loop
# running = True
# while running:
#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             running = False

#     # Fill the screen with a color (e.g., black)
#     screen.fill((0, 0, 0))

#     # Update the display
#     pygame.display.flip()

#     # Cap the frame rate to 60 FPS
#     clock.tick(60)

# # Quit Pygame
# pygame.quit()
# sys.exit()

import matplotlib.pyplot as plt

# Data for the plot
x = [1, 2, 3, 4]
y = [2, 3, 5, 13]

# Create the plot
plt.plot(x, y, marker='o')

# Add labels and title
plt.xlabel('X Axis')
plt.ylabel('Y Axis')
plt.title('Prime Numbers Plot')

# Show the plot
plt.show()