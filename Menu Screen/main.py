# menu

# imports
import pygame
import button
import settings as sett

# initialize pygame
pygame.init()

# pygame window
screen = pygame.display.set_mode((sett.width, sett.height))
pygame.display.set_caption('Network Rush')

# load buttons
start_img = pygame.image.load('Menu Screen/images/startButton.png').convert_alpha()
quit_img = pygame.image.load('Menu Screen/images/quitButton.png').convert_alpha()
sett_img = pygame.image.load('Menu Screen/images/settingButton.png').convert_alpha()
index_img = pygame.image.load('Menu Screen/images/indexButton.png').convert_alpha()
# background image
start_screen = pygame.image.load('Menu Screen/images/startScreen.png').convert_alpha()

# create button on screen
start_button = button.Button(96, 500, start_img, 1)
quit_button = button.Button(768, 500, quit_img, 1)
sett_button = button.Button(544, 500, sett_img, 1)
index_button = button.Button(320, 500, index_img, 1)

# main loop
running = True
while running:

    # background
    screen.blit(start_screen, (0, 0))

    # insert/draw buttons
    if start_button.draw(screen):
        print('start')
    elif quit_button.draw(screen):
        running = False
    elif sett_button.draw(screen):
        print('settings')
    elif index_button.draw(screen):
        print('index')

    # event handler
    for event in pygame.event.get():
        # quit game
        if event.type == pygame.QUIT:
            running = False

    # updates
    pygame.display.update()

# end main loop
pygame.quit()