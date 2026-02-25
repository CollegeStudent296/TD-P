# buttons

import pygame

class Button():
    def __init__(self, x, y, image, singleClick):
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        self.clicked = False
        self.singleClick = singleClick
    
    def draw(self, surface):
        action = False
        # get mouse pos
        pos = pygame.mouse.get_pos()

        # check mouseover and clicked conditions
        if self.rect.collidepoint(pos):
            if pygame.mouse.get_pressed()[0] == 1 and self.clicked == False:
                action = True
                # if single click type, set to true
                if self.singleClick:
                    self.clicked = True

        if pygame.mouse.get_pressed()[0] == 0:
            self.clicked = False
        # draw to screen
        surface.blit(self.image, self.rect)

        return action