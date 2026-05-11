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
# vel_y
jumping = False
#the player 
class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = n_image #sprite
        self.rect = self.image.get_rect() #hitbox
        self.speed = 10
    
    def update(self): #movement and collision detection
        global jumping, vel_y
        if self.rect.y < 600 and not jumping:
            self.rect.y += gravity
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
                    if self.rect.x > WINDOW_WIDTH-self.image.get_width(): self.rect.x -= self.speed
            if keys[pygame.K_UP] and not jumping:
                vel_y = -40  # Negative value to move up 
                jumping = True
        
        pass

class thing(pygame.sprite.Sprite):
    def __init__(self, name):
        super().__init__()
        self.name = name
        self.image = pygame.transform.smoothscale((pygame.image.load(f'sprites/{self.name}.jpg')), (50,50))
        self.rect = self.image.get_rect()
    
    def update(self):
        pass

class ground(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.transform.smoothscale((pygame.image.load('sprites/ground.png')), (1000,50))
        self.rect = self.image.get_rect()
    
    def update(self):
        pass

class platform(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.transform.smoothscale((pygame.image.load('sprites/platform.png')), (300,20))
        self.rect = self.image.get_rect()
    
    def update(self):
        pass

# Create sprite group
all_objects = pygame.sprite.Group()
all_characters = pygame.sprite.Group()
all_ground = pygame.sprite.Group()

# create sprites
nero = Player()
orb = thing('gun')
thefloor = ground()
plat1 = platform()
plat2 = platform()

#object positions
nero.rect.center = (WINDOW_WIDTH // 2, 500)
orb.rect.center = (random.randint(0, 950), random.randint(0, 700))
thefloor.rect.center = (WINDOW_WIDTH // 2, 700)
plat1.rect.center = (600, 540)
plat2.rect.center = (200, 400)
    
all_characters.add(nero)
all_objects.add(orb)
all_ground.add(thefloor)
all_ground.add(plat1)
all_ground.add(plat2)

# Main game loop
def main_game_loop():
    looping = True
    while looping:
        # Handle events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                looping = False
        
        # Game logic and processing goes here
        # This is where you would update character positions, check collisions, etc.
        global jumping, vel_y
        if jumping:
            nero.rect.y += vel_y  # Update position
            vel_y += gravity   # Gravity pulls down

            if nero.rect.y >= 600:
                nero.rect.y = 600
                jumping = False
                vel_y = 0
            
        pygame.sprite.spritecollide(nero, all_objects, True, pygame.sprite.collide_mask) # 'True' removes collided enemies

        # all_objects.update()
        all_characters.update()

        # Render elements of the game
        WINDOW.fill(BACKGROUND_COLOR) # Fill the background with a color
        
        # Drawing commands go here (e.g., drawing shapes, images)
        all_objects.draw(WINDOW)
        all_ground.draw(WINDOW)
        all_characters.draw(WINDOW)


        # Update the display
        pygame.display.update()
        
        # Control the frame rate
        fpsClock.tick(FPS)

    # Quit Pygame and exit the system when the loop ends
    pygame.quit()
    sys.exit()

main_game_loop()