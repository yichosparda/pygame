import pygame
import sys
import random

# Initialize Pygame
pygame.init()

# Game Setup
WINDOW_WIDTH = 1000
WINDOW_HEIGHT = 750
FPS = 60
BACKGROUND_COLOR = (255, 255, 255) # White color

# Create the display window
WINDOW = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SCALED)
pygame.display.set_caption('computer may cry')

# Clock for controlling frame rate
fpsClock = pygame.time.Clock()

n_image = pygame.image.load('sprites/Nero.jpg')
n_image = pygame.transform.smoothscale(n_image, (70, 80))

gravity = 5
vel_y =0
jumping = False
# on_ground = True

#the player 
class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = n_image #sprite
        self.rect = self.image.get_rect() #hitbox
        self.speed = 10
    
    def update(self): #movement and collision detection
        global jumping, vel_y, on_ground
        keys = pygame.key.get_pressed()
        if 0 <= self.rect.x <= WINDOW_WIDTH-self.image.get_width() and 0 <= self.rect.y <= 600:
            if keys[pygame.K_LEFT]:
                self.rect.x -= self.speed
                if self.rect.x < 0: self.rect.x = 0
                if keys[pygame.K_x]:
                    self.rect.x -= self.speed*2
                    if self.rect.x < 0: self.rect.x = 0
            if keys[pygame.K_RIGHT]:
                self.rect.x += self.speed
                if self.rect.x > WINDOW_WIDTH-self.image.get_width(): self.rect.x -= self.speed
                if keys[pygame.K_x]:
                    self.rect.x += self.speed*2
                    if self.rect.x > WINDOW_WIDTH-self.image.get_width(): self.rect.x -= self.speed*2
            if keys[pygame.K_UP] and not jumping:
                vel_y = -40  # Negative value to move up 
                jumping = True
                # on_ground = False
        pass

class thing(pygame.sprite.Sprite):
    def __init__(self, name):
        super().__init__()
        self.name = name
        self.image = pygame.transform.smoothscale((pygame.image.load(f'sprites/{self.name}.jpg')), (50,50))
        self.rect = self.image.get_rect()
    
    def update(self):
        pass

class platform(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.transform.smoothscale((pygame.image.load('sprites/platform.png')), (300,30))
        self.rect = self.image.get_rect()
    
    def update(self):
        keys = pygame.key.get_pressed()
        # if 0 <= self.rect.x <= WINDOW_WIDTH-self.image.get_width() and 0 <= self.rect.y <= 600:
        if keys[pygame.K_LEFT]:
            self.rect.x += 10
            if keys[pygame.K_x]:
                self.rect.x += 20
        if keys[pygame.K_RIGHT]:
            self.rect.x -= 10
            if keys[pygame.K_x]:
                self.rect.x -= 20

class ground(platform):
    def __init__(self):
        super().__init__()
        self.image = pygame.transform.smoothscale((pygame.image.load('sprites/ground.png')), (1000,50))
        self.rect = self.image.get_rect()
    
    def update(self):
        pass

# Create sprite group
all_objects = pygame.sprite.Group()
all_characters = pygame.sprite.Group()
all_ground = pygame.sprite.Group()
all_platforms = pygame.sprite.Group()

# create sprites
nero = Player()
orb = thing('gun')
thefloor = ground()
plat1 = platform()
plat2 = platform()

#object positions
nero.rect.center = (200, 600)
orb.rect.center = (random.randint(0, 950), random.randint(0, 700))
thefloor.rect.center = (WINDOW_WIDTH // 2, 700)
plat1.rect.center = (600, 540)
plat2.rect.center = (200, 400)
    
all_characters.add(nero)
all_objects.add(orb)
all_ground.add(thefloor)
all_platforms.add(plat1)
all_platforms.add(plat2)

# Main game loop
def main_game_loop():
    global jumping, vel_y, on_ground
    looping = True
    while looping:
        # Handle events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                looping = False
        
        # Game logic and processing goes here
        # This is where you would update character positions, check collisions, etc.

        # gravity code
        if nero.rect.bottom < thefloor.rect.top and not jumping:
            nero.rect.y += vel_y  # Update position
            vel_y += gravity
            if nero.rect.bottom >= thefloor.rect.top:
                nero.rect.bottom = thefloor.rect.top
                vel_y = 0

        #jumping code
        if jumping:
            nero.rect.y += vel_y  # Update position
            vel_y += gravity   # Gravity pulls down

            if nero.rect.bottom >= thefloor.rect.top:
                nero.rect.bottom = thefloor.rect.top
                jumping = False
                on_ground = True
                vel_y = 0
                
            
        pygame.sprite.spritecollide(nero, all_objects, True, pygame.sprite.collide_mask) # 'True' removes collided enemies

        for sprite in all_platforms:
            if nero.rect.colliderect(sprite.rect):
                if vel_y > 0 and nero.rect.bottom - vel_y <= sprite.rect.top:
                    # landed on top
                    nero.rect.bottom = sprite.rect.top
                    vel_y = 0
                    jumping = False
                    # on_ground = True

                # elif vel_y < 0 and nero.rect.top - vel_y >= sprite.rect.bottom:
                #     # hit bottom
                #     nero.rect.top = sprite.rect.bottom
                #     vel_y = 0

        # if 100 <= nero.rect.x <= 900-nero.image.get_width():
        #     if keys[pygame.K_LEFT]:
        #         self.rect.x -= self.speed
        #         if self.rect.x < 0: self.rect.x = 0
        #         if keys[pygame.K_x]:
        #             self.rect.x -= self.speed*2
        #             if self.rect.x < 0: self.rect.x = 0
        #     if keys[pygame.K_RIGHT]:
        #         self.rect.x += self.speed
        #         if self.rect.x > WINDOW_WIDTH-self.image.get_width(): self.rect.x -= self.speed
        #         if keys[pygame.K_x]:
        #             self.rect.x += self.speed*2
        #             if self.rect.x > WINDOW_WIDTH-self.image.get_width(): self.rect.x -= self.speed

        all_objects.update()
        all_characters.update()
        all_platforms.update()

        # Render elements of the game
        WINDOW.fill(BACKGROUND_COLOR) # Fill the background with a color
        
        # Drawing commands go here (e.g., drawing shapes, images)
        all_objects.draw(WINDOW)
        all_ground.draw(WINDOW)
        all_platforms.draw(WINDOW)
        all_characters.draw(WINDOW)


        # Update the display
        pygame.display.update()
        
        # Control the frame rate
        fpsClock.tick(FPS)

    # Quit Pygame and exit the system when the loop ends
    pygame.quit()
    sys.exit()

main_game_loop()