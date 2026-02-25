#button
import pygame

#button class
class Button ():
    def __init__(self, x, y, image, scale):
        #get images size
        img_width = image.get_width()
        img_hight = image.get_height()
        #make image use???
        self.image = pygame.transform.scale(image, (int(img_width * scale), int(img_hight * scale)))
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        self.cliked = False
 
    #button on screen
    def draw (self, surface):
        action = False
        #get mouse position
        pos = pygame.mouse.get_pos()
        #check mouse over and click condision
        if self.rect.collidepoint(pos):
            if pygame.mouse.get_pressed()[0] == 1 and self.cliked == False:
                self.cliked = True
                action = True
        #make it to cklick more then once
        if pygame.mouse.get_pressed()[0] == 0:
            self.cliked = False
        #draw button on screen
        surface.blit(self.image, (self.rect.x, self.rect.y))

        #returns
        return action