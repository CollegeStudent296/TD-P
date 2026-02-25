import pygame, sys, json
from enemy import Enemy
from world import World
from turret import Turret
from buttons import Button
from menu import Menu
import constants as const

# init
pygame.init()

# clock
clock = pygame.time.Clock()

# win
WIN = pygame.display.set_mode((const.WIDTH, const.HEIGHT))
pygame.display.set_caption("Network Rush")

####################
## GAME VARIABLES ##
####################
placingTurrets = False
playArea = pygame.Rect(0, 0, const.WIDTH, const.HEIGHT - 500)

####################
## LOADING IMAGES ##
####################
# Buy Menu
buyMenuImage = pygame.image.load("Assets/UI/buyMenu.png").convert_alpha()
# buttons
buyTurretImage = pygame.image.load("Assets/buttons/buyTurret.png").convert_alpha()
cancelImage = pygame.image.load("Assets/buttons/cancel.png").convert_alpha()

# maps
mapImage = pygame.image.load("Assets/Maps/TestMap.png").convert_alpha()

# enemies
enemyImage = pygame.image.load('Assets/enemies/enemy_1.png').convert_alpha()

# turret
cursorTurret = pygame.image.load("Assets/Towers/turret.png").convert_alpha()


#load json data for level
with open("levels/TestMap.tmj") as file:
    worldData = json.load(file)

   
#################
## CREATING UI ##
#################

buyMenu = Menu(0, 908, buyMenuImage)


#####################
## CREATING TURRET ##
#####################
def createTurret(mousePos):
    mouseTileX = mousePos[0] // const.TILESIZE
    mouseTileY = mousePos[1] // const.TILESIZE

    # calc sequential num of tile
    mouseTileNum = (mouseTileY * const.COLS) + mouseTileX
    
    # check if path
    if world.tileMap[mouseTileNum] == 4 and pygame.Rect.collidepoint(playArea, cursorPos) == True:
            #check for empty space
        spaceFree = True
        for turret in turretGroup:
            if (mouseTileX, mouseTileY) == (turret.tileX, turret.tileY):
                spaceFree = False
        if spaceFree == True:
            newTurret = Turret(cursorTurret, mouseTileX, mouseTileY)
            turretGroup.add(newTurret)

##################
## CREATING MAP ##
##################
world = World(worldData, mapImage)
world.processData()

############
## GROUPS ##
############
enemyGroup = pygame.sprite.Group()
turretGroup = pygame.sprite.Group()

######################
## CREATING ENEMIES ##
######################
enemy = Enemy(world.waypoints, enemyImage)
enemyGroup.add(enemy)

######################
## CREATING BUTTONS ##
######################
turretButton = Button(const.WIDTH + -1600, 1000, buyTurretImage, True)
cancelButton = Button(const.WIDTH + -1400, 1000, cancelImage, True)

###############
## GAME LOOP ##
###############
while True:

    clock.tick(const.FPS)

    ######################
    ## UPDATING SECTION ##
    ######################

    # update groups
    enemyGroup.update()

    #####################
    ## DRAWING SECTION ##
    #####################

    # draw level
    world.draw(WIN)

    # draw groups
    enemyGroup.draw(WIN)
    for turret in turretGroup:
        turret.draw(WIN)

    # Draw Buy Menu
    buyMenu.draw(WIN)

    # Draw buttons
    # Buttons for placing turrets
    if turretButton.draw(WIN):
        placingTurrets = True
    # if placing turrets - show cancel button
    if placingTurrets == True:
        # show Turret when in playArea
        cursorRect = cursorTurret.get_rect()
        cursorPos = pygame.mouse.get_pos()
        cursorRect.center = cursorPos
        if pygame.Rect.collidepoint(playArea, cursorPos) == True:
            WIN.blit(cursorTurret, cursorRect)
        if cancelButton.draw(WIN):
            placingTurrets = False
    
    ###################
    ## EVENT HANDLER ##
    ###################
    for event in pygame.event.get():
        # quitting game
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit(0)
            
        # mouse click
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mousePos = pygame.mouse.get_pos()

            # check if mouse is on map
            if mousePos[0] < const.WIDTH and mousePos[1] < const.HEIGHT:
                if placingTurrets == True:
                    createTurret(mousePos)

    # updating display
    pygame.display.update()

