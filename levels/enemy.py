# Our enemies
# The creation of; this is purely placeholder enemies right now
# whilst I get a functioning map for testing and proper
# implementation
import pygame
from pygame.math import Vector2
import math

class Enemy(pygame.sprite.Sprite):
    def __init__(self, waypoints, image):
        pygame.sprite.Sprite.__init__(self)
        self.waypoints = waypoints
        self.pos = Vector2(self.waypoints[0])
        self.targetWaypoint = 1
        self.speed = 2
        self.angle = 0
        self.originalImage = image
        self.image = pygame.transform.rotate(self.originalImage, self.angle)
        self.rect = self.image.get_rect()
        self.rect.center = self.pos

    def update(self):
        self.move()
        self.rotate()

    def move(self):
        # define target waypoint
        if self.targetWaypoint < len(self.waypoints):
            self.target = Vector2(self.waypoints[self.targetWaypoint])
            self.movement = self.target - self.pos
        else:
            # enemy at end of path
            self.kill()

        # calc distance to target
        dist = self.movement.length()
        # check remaining dist > enemy speed
        if dist >= self.speed:
            self.pos += self.movement.normalize() * self.speed
        else:
            if dist != 0:
                self.pos += self.movement.normalize() * dist
            self.targetWaypoint += 1

    def rotate(self):
        # calc dist to next waypoint
        dist = self.target - self.pos
        # use dist to calc angle
        self.angle = math.degrees(math.atan2(-dist[1], dist[0]))
        # rotate image and update
        self.image = pygame.transform.rotate(self.originalImage, self.angle)
        self.rect = self.image.get_rect()
        self.rect.center = self.pos

