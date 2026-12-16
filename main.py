import pygame
import sys

pygame.init()

SCREEN_WIDTH = 1612
SCREEN_HEIGHT = 720

BLUE = (0,0,255)

RED = (255,0,0)

YELLOW = (255,255,0)


## BALL 1 MOVE FORMULA_______##

radius_1 = 200

x_1 = 320

y_1 = 250

velocity_1_x = 5

velocity_1_y = 5

## END OF BALL 1 FORMULA_______##



## BALL 2 MOVE FORMULA_______##

radius_2 = 150

x_2 = 350

y_2 = 250

velocity_2_x = 4

velocity_2_y = 4

## END OF BALL 2 FORMULA______##



## BALL 3 MOVE FORMULA________##

radius_3 = 150

x_3 = 350

y_3 = 250

velocity_3_x = 6

velocity_3_y = 6

## END OF BALL 3 FORMULA_______##



screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))

pygame.display.set_caption("BOUNCING BALLS")

running = True

clock = pygame.time.Clock()

while running:
    
    for event in pygame.event.get():
        
        if event.type == pygame.QUIT:
            
            running = False
            
            
    ## BALL 1 UPDATE ##        
              
    x_1 += velocity_1_x 
    
    y_1 += velocity_1_y
    
    ## END OF UPDATE ##
    
    
    
    ## BALL 2 UPDATE ##
    
    x_2 += velocity_2_x
    
    y_2 += velocity_2_y
    
    ## END OF UPDATE ##
    
    
    
    ## BALL 3 UPDATE ##
    
    x_3 += velocity_3_x
    
    y_3 += velocity_3_y
       
    ## BALL 1 BOUNCE FORMULA ##    
    
    
    
    if x_1 - radius_1 < 0 or x_1 + radius_1 > SCREEN_WIDTH:
        
        velocity_1_x = - velocity_1_x
        
    if y_1 - radius_1 < 0 or y_1 + radius_1 > SCREEN_HEIGHT:
        
        velocity_1_y = -velocity_1_y
        
    ## END OF BALL 1 BOUNCE FORMULA ##
    
     
     
    ## BALL 2 BOUNCE FORMULA ##   
    
    if x_2 - radius_2 < 0 or x_2 + radius_2 > SCREEN_WIDTH:
        
        velocity_2_x = -velocity_2_x
        
    if y_2 - radius_2 < 0 or y_2 + radius_2 > SCREEN_HEIGHT:
        
        velocity_2_y = -velocity_2_y          
    ## END OF BALL 2 BOUNCE FORMULA ##
    
    
    
    ## BALL 3 BOUNCE FORMULA ##
    
    if x_3 - radius_3 < 0 or x_3 + radius_3 > SCREEN_WIDTH:
        
        velocity_3_x = -velocity_3_x
        
        
    if y_3 - radius_3 < 0 or y_3 + radius_3 > SCREEN_HEIGHT:
        
        velocity_3_y = - velocity_3_y              
    ## END OF BALL 3 BOUNCE FORMULA ##
           
        
    screen.fill((255,165,0))
    
    pygame.draw.circle(screen,BLUE,(x_1,y_1,),50,20)
    
    pygame.draw.circle(screen,RED,(x_2,y_2),40,20)
    
    pygame.draw.circle(screen,YELLOW,(x_3,y_3),40,20)
    
              
    pygame.display.flip()
    
    clock.tick(60)
          


pygame.quit()

sys.exit()
