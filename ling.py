import pygame
import sys
import random
import itertools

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

n_image = pygame.image.load('sprites/Nero.png')
n_image = pygame.transform.smoothscale(n_image, (70, 80))

game_state = "menu" 
gravity = 4
speed = 10
vel_y = 0
jumping = False
# on_ground = True

#the player 
class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = n_image #sprite
        self.rect = self.image.get_rect() #hitbox
    
    def update(self): #movement and collision detection
        global jumping, vel_y, speed
        keys = pygame.key.get_pressed()
        if self.rect.x<300 or self.rect.x>700:
            speed =20
        else: speed=10

        if keys[pygame.K_LEFT]and self.rect.x>300:
            self.rect.x -= 10
            if keys[pygame.K_x]:
                self.rect.x -= 20
        if keys[pygame.K_RIGHT] and self.rect.x<700:
            self.rect.x += 10
            if keys[pygame.K_x]:
                self.rect.x += 20

        if keys[pygame.K_UP] and not jumping:
            vel_y = -40  # Negative value to move up 
            jumping = True
            # on_ground = False
        pass

class thing(pygame.sprite.Sprite):
    def __init__(self, name):
        super().__init__()
        self.name = name
        self.image = pygame.transform.smoothscale((pygame.image.load(f'sprites/{self.name}.png')), (50,50))
        self.rect = self.image.get_rect()
    
    # def update(self):
    #     pass

class platform(thing):
    def __init__(self, name):
        super().__init__('platform')
        self.name = name
        if name =='platform': self.image = pygame.transform.smoothscale((pygame.image.load(f'sprites/{self.name}.png')), (507, 37))
        elif name =='platform2': self.image = pygame.transform.smoothscale((pygame.image.load(f'sprites/{self.name}.png')), (332, 36))
        elif name =='platform3': self.image = pygame.transform.smoothscale((pygame.image.load(f'sprites/{self.name}.png')), (156, 37))
        elif name =='spikes': self.image = pygame.transform.smoothscale((pygame.image.load(f'sprites/{self.name}.png')), (161, 32))
        self.rect = self.image.get_rect()
    
    # def update(self):
    #     if self.name == "spikes":
    #         self.rect =

class ground(thing):
    def __init__(self):
        super().__init__('ground')
        self.image = pygame.transform.smoothscale((pygame.image.load('sprites/ground.png')), (1000,92))
        self.rect = self.image.get_rect()
    
    # def update(self):
    #     pass

# def reset():
#     global jumping, vel_y
#     nero.rect.center = (200, 600)
#     orb.rect.center = (random.randint(0, 950), random.randint(0, 700))
#     thefloor.rect.center = (WINDOW_WIDTH // 2, 700)
#     plat1.rect.center = (600, 540)
#     plat2.rect.center = (200, 400)
#     plat3.rect.center = (1600, 400)
#     jumping = False
#     vel_y = 0
    # on_ground = True

# Create sprite group
all_objects = pygame.sprite.Group()
all_characters = pygame.sprite.Group()
all_ground = pygame.sprite.Group()
all_platforms = pygame.sprite.Group()
all_buttons = pygame.sprite.Group()
all_spikes = pygame.sprite.Group()

# create sprites
nero = Player()
orb = thing('orb')
thefloor = ground()
plat1 = platform("platform3")
plat2 = platform("platform2")
plat3 = platform("platform")
spike1 = platform("spikes")
win = thing('win')

def posit_level1():
    nero.rect.center = (300, 600)
    orb.rect.center = (random.randint(0, 950), random.randint(0, 700))
    thefloor.rect.center = (WINDOW_WIDTH // 2, 705)
    plat1.rect.center = (600, 540)
    plat2.rect.center = (200, 400)
    plat3.rect.center = (1600, 400)
    spike1.rect.center = (1000, 650)
    win.rect.center = (200, 600)

# def draw_level1():
#     posit_level1()

# Keep initial level positions ready for gameplay.
posit_level1()

all_characters.add(nero)
all_objects.add(orb)
all_objects.add(win)
all_ground.add(thefloor)
all_platforms.add(plat1)
all_platforms.add(plat2)
all_platforms.add(plat3)
all_spikes.add(spike1)

def draw_game():
    all_objects.draw(WINDOW)
    all_ground.draw(WINDOW)
    all_platforms.draw(WINDOW)
    all_characters.draw(WINDOW)
    all_spikes.draw(WINDOW)

def draw_menu():
    all_buttons.draw(WINDOW)

class button(pygame.sprite.Sprite):
    def __init__(self, name):
        super().__init__()
        self.name = name
        self.image = pygame.transform.smoothscale((pygame.image.load(f'sprites/{self.name}.png')), (100,30))
        self.rect = self.image.get_rect()

    def update(self, event=None):
        global game_state
        if event and event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                game_state = "game"
                posit_level1()

play_button = button("play")  # Create ONCE
play_button.rect.center = (500, 375)
all_buttons.add(play_button)

# Main game loop
def main_game_loop():
    global jumping, vel_y, on_ground, game_state
    looping = True
    while looping:
        # Handle events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                looping = False
            elif game_state == "menu":
                for button in all_buttons:
                    button.update(event)
        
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
        hits =  pygame.sprite.spritecollide(nero, all_spikes, False, pygame.sprite.collide_mask)
        if hits:
            game_state = "game_over"

        for sprite in all_platforms:
            if nero.rect.colliderect(sprite.rect):
                if vel_y > 0 and nero.rect.bottom - vel_y <= sprite.rect.top:
                    # landed on top
                    nero.rect.bottom = sprite.rect.top
                    vel_y = 0
                    jumping = False
        
        for sprite in itertools.chain(all_platforms, all_objects, all_spikes):
            keys = pygame.key.get_pressed()
            # if 0 <= self.rect.x <= WINDOW_WIDTH-self.image.get_width() and 0 <= self.rect.y <= 600:
            if keys[pygame.K_LEFT]:
                sprite.rect.x += 10
                if keys[pygame.K_x]:
                    sprite.rect.x += 20
            if keys[pygame.K_RIGHT]:
                sprite.rect.x -= 10
                if keys[pygame.K_x]:
                    sprite.rect.x -= 20

        all_objects.update()
        all_characters.update()
        all_platforms.update()
        all_buttons.update()

        # Render elements of the game
        WINDOW.fill(BACKGROUND_COLOR) # Fill the background with a color
        
        # Drawing commands go here (e.g., drawing shapes, images)
        if game_state == "menu":
            draw_menu()
        elif game_state == "game":
            draw_game()
        elif game_state == "game_over":
            # For now, return to the menu when game ends
            posit_level1()
            draw_game()
            game_state="game"
        # else:
        #     draw_game()


        # Update the display
        pygame.display.update()
        
        # Control the frame rate
        fpsClock.tick(FPS)

    # Quit Pygame and exit the system when the loop ends
    pygame.quit()

if __name__ == "__main__":
    main_game_loop()
    sys.exit()