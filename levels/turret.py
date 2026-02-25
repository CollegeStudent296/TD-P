# Our turrets
# The creation of; this is purely placeholder turrets right now
# whilst I get a functioning map for testing and proper
# implementation

import pygame
import constants as const

class Turret(pygame.sprite.Sprite):
    def __init__(self, image, tileX, tileY):
        pygame.sprite.Sprite.__init__(self)
        self.range = 90
        self.tileX = tileX
        self.tileY = tileY
        # calc centre co-ords
        self.x = (self.tileX + 0.5) * const.TILESIZE
        self.y = (self.tileY + 0.5) * const.TILESIZE
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.center = (self.x, self.y)

        # range
        self.rangeImage = pygame.Surface((self.range * 2, self.range * 2))
        self.rangeImage.fill ((0, 0, 0))
        self.rangeImage.set_colorkey(0, 0)
        pygame.draw.circle(self.rangeImage, "grey100", (self.range, self.range), self.range)
        self.rangeImage.set_alpha(100)
        self.rangeRect = self.rangeImage.get_rect()
        self.rangeRect.center = self.rect.center

        def draw(self, surface):
            surface.blit(self.image, self.rect)
            suface.blit(self.rangeImage, self.rangeRect)
            