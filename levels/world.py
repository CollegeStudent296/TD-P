# Testing Map 
# The creation of; this is purely placeholder map right now
# whilst I get a functioning map for testing and proper
# implementation

import pygame

class World():
    def __init__(self, data, mapImage):
        self.tileMap = []
        self.waypoints = []
        self.levelData = data
        self.image = mapImage

    def processData(self):
        # parse through data - extract relevant info
        for layer in self.levelData["layers"]:
            if layer["name"] == "Tile Layer 1":
                self.tileMap = layer["data"]
            elif layer["name"] == "waypoints":
                for obj in layer["objects"]:
                    waypointData = obj["polyline"]
                    self.processWaypoints(waypointData)

    def processWaypoints(self, data):
        # iterate through waypoints - extracting sets of x & y co-ords
        for point in data:
            tempX = point.get("x") 
            tempY = point.get("y") + 610 # this is a temporary fix, mayb a possible proper fix in future, who knows?
            self.waypoints.append((tempX, tempY))

    def draw(self, surface):
        surface.blit(self.image, (0,0))