import pygame
import random
import asynchio

pygame.init()

#Create the screen
width, height = 800,600
screen = pygame.display.set_mode((width, height))

#Get the image that will be the background
bg_image = pygame.image.load("burgerBackground.png")

#Name of game displayed in the window
pygame.display.set_caption("Cheeseburger Clicker")

#Set the game speed
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)
FPS = 60

#Create the Burger class, this is the clickable burger
class Burger(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        #The surface size will roughly match the image size
        self.image = pygame.Surface((266,265))
        self.rect = self.image.get_rect()
        self.rect.center = (width//2,height//2)
        #Bring in image, it was a large image so I scale it down
        self.image = pygame.transform.scale_by(pygame.image.load("cheeseburger.png").convert_alpha(),0.1)

class BurgerRain(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        #The surface size will match the image size
        self.image = pygame.Surface((32,32))
        self.rect = self.image.get_rect()
        self.rect.center = (random.randint(16,width-16),-32)
        self.image = pygame.image.load("foodSplit\\food087.png").convert_alpha()
    
    def update(self):
        self.rect.move_ip(0,random.choice([4,8,16,32,64]))
        if self.rect.top >= height:
            self.kill()

        
cb1 = Burger()
burgers = pygame.sprite.Group()
burgers.add(cb1)

rain = pygame.sprite.Group()

score = 0
scoreMult = 1.0
autoClick = False
autoClickBase = 0.25
autoClickAdd = autoClickBase / FPS
target = 10

run = True
rainDraw = False
async def main():
    #sets the framerate for the game
    clock.tick(FPS)
    
    #set the screen background color
    #screen.fill((175,150,175))
    screen.blit(bg_image,(0,0))
    
    #Draw sprite groups to the screen
    burgers.draw(screen)
    
    if autoClick:
        score += autoClickAdd
    
    #Have pygame check for events and make the game respond to them
    for event in pygame.event.get():
        #If the user clicks the close button it updates run and will stop the program
        if event.type == pygame.QUIT:
            run = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            x,y = event.pos
            
            for b in burgers:
                if b.rect.collidepoint(x,y):
                    score += 1 * scoreMult
                    
    if score >= target:
        target *= 2
        scoreMult += 0.25
        autoClickBase += 0.05
        rainDraw = True
        autoClick = True
        if len(rain) < 5000:
            for i in range(250):
                rain1 = BurgerRain()
                rain.add(rain1)
        rain.draw(screen)
        print(rain)
    if rainDraw:
        rain.update()
        rain.draw(screen)
    if not rain:
        rainDraw = False
        #reload the rain canon
        if len(rain) < 5000:
            for i in range(250):
                rain1 = BurgerRain()
                rain.add(rain1)

    # Display score
    score_text = font.render(f"Score: {round(score,2)} Target: {target}", True, (0,255,0))
    screen.blit(score_text, (10, 10))
    
    pygame.display.flip()
    clock.tick(FPS)
    await asyncio.sleep(0)  # Let other tasks run

# This is the program entry point
asyncio.run(main()) 
