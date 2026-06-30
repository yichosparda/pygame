import pygame
import sys
import random
import itertools
import pygame_widgets
import requests
from pygame_widgets.textbox import TextBox

# Read the server IP
with open("config.txt") as f:
    SERVER = f"http://{f.read().strip()}:8000"
# Initialize Pygame
pygame.init()
pygame.font.init()
font = pygame.font.Font("fonts/Pixelify_Sans/Pixelify_Sans/PixelifySans-VariableFont_wght.ttf", 30)
title_font = pygame.font.Font("fonts/Pixelify_Sans/Pixelify_Sans/PixelifySans-VariableFont_wght.ttf", 100)

# Game Setup
WINDOW_WIDTH = 1000
WINDOW_HEIGHT = 750
FPS = 80
BACKGROUND_COLOR = (255, 255, 255) # White color

# Create the display window
WINDOW = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SCALED)
pygame.display.set_caption('Jumpsona')

# Clock for controlling frame rate
fpsClock = pygame.time.Clock()

leaderboard_data = []
leaderboard_error = None
easy_scores = []
hard_scores = []
game_state = "menu" 
game_difficulty = None
gravity = 3
speed = 10
vel_y = 0
on_ground = False
score = 0
timer = 0
last_tick = 0
deaths = 0
uploaded = False

controls = {
    "left": pygame.K_LEFT,
    "right": pygame.K_RIGHT,
    "jump": pygame.K_UP
}

submit_rect = pygame.Rect(375, 575, 250, 50)
name_box = TextBox(
    WINDOW,
    300,
    500,
    400,
    50,
    fontSize=30
)
# name_box.setMaxLength(12)
name_box.hide()
waiting_for = None

gamebg = pygame.transform.scale(pygame.image.load("backgrounds/gamebg.png").convert(), (1000, 750))
mainbg = pygame.transform.scale(pygame.image.load("backgrounds/main.png").convert(), (1000, 750))
bg = pygame.transform.scale(pygame.image.load("backgrounds/bg.png").convert(), (1000, 750))
gamewinbg = pygame.transform.scale(pygame.image.load("backgrounds/winbg.png").convert(), (1000, 750))
gameoverbg = pygame.transform.scale(pygame.image.load("backgrounds/gameover.png").convert(), (1000, 750))

#the player 
class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = n_image #sprite
        self.rect = self.image.get_rect() #hitbox
    
    def update(self): #movement and collision detection
        global on_ground, vel_y, speed, timer, last_tick
        keys = pygame.key.get_pressed()
        if game_state == "game":
            now = pygame.time.get_ticks()
            timer += (now - last_tick) / 1000
            last_tick = now
        else:
            last_tick = pygame.time.get_ticks()

        if keys[controls["jump"]] and on_ground:
            vel_y = -40
            on_ground = False
        pass

# in game objects
class thing(pygame.sprite.Sprite):
    def __init__(self, name):
        super().__init__()
        self.name = name
        self.image = pygame.transform.smoothscale((pygame.image.load(f'sprites/{self.name}.png').convert_alpha()), (50,50))
        self.rect = self.image.get_rect()
    
    # def update(self):
    #     pass

# in game platforms
class platform(thing):
    def __init__(self, name):
        super().__init__('platform')
        self.name = name
        if name =='platform': self.image = pygame.transform.smoothscale((pygame.image.load(f'sprites/{self.name}.png').convert_alpha()), (507, 37))
        elif name =='platform2': self.image = pygame.transform.smoothscale((pygame.image.load(f'sprites/{self.name}.png').convert_alpha()), (332, 36))
        elif name =='platform3': self.image = pygame.transform.smoothscale((pygame.image.load(f'sprites/{self.name}.png').convert_alpha()), (156, 37))
        elif name =='spikes': self.image = pygame.transform.smoothscale((pygame.image.load(f'sprites/{self.name}.png').convert_alpha()), (161, 32))
        elif name =='spikes2': self.image = pygame.transform.smoothscale((pygame.image.load(f'sprites/{self.name}.png').convert_alpha()), (646, 32))
        self.rect = self.image.get_rect()
    
    # def update(self):
    #     if self.name == "spikes":
    #         self.rect =


class ground(thing):
    def __init__(self):
        super().__init__('ground')
        self.image = pygame.transform.smoothscale((pygame.image.load('sprites/ground.png').convert_alpha()), (1000,92))
        self.rect = self.image.get_rect()

# Create sprite group
all_objects = pygame.sprite.Group()
all_ends = pygame.sprite.Group()
all_characters = pygame.sprite.Group()
all_ground = pygame.sprite.Group()
all_platforms = pygame.sprite.Group()
all_buttons = pygame.sprite.Group()
all_spikes = pygame.sprite.Group()

# create sprites
n_image = pygame.image.load('sprites/Nero.png')
n_image = pygame.transform.smoothscale(n_image, (70, 80))
nero = Player()
thefloor = ground()
all_characters.add(nero)
all_ground.add(thefloor)

def create_level1(status):
    global start, end, orb1, orb2, orb3, orb4, orb5, orb6, orb7, orb8, orb9,orb10
    nero.rect.center = (WINDOW_WIDTH // 2, 600)
    thefloor.rect.center = (WINDOW_WIDTH // 2, 705)
    all_platforms.empty()
    all_spikes.empty()
    all_ends.empty()
    if status == 'start' : all_objects.empty()

    # ---------- Platforms ----------
    platform_data = [
        ("platform3", (600, 500)),
        ("platform2", (300, 300)),
        ("platform", (1900, 400)),
        ("platform3", (1000, 400)),
        ("platform3", (1400, 300)),

        ("platform3", (2350, 520)),
        ("platform2", (2720, 390)),
        ("platform", (3120, 260)),
        ("platform3", (3530, 500)),
        ("platform2", (3920, 330)),
        ("platform3", (4330, 210)),
        ("platform", (4720, 420)),
        ("platform3", (5120, 270)),
        ("platform2", (5510, 470)),
        ("platform3", (5920, 250)),

        ("platform2", (6300, 420)),
        ("platform3", (6700, 300)),
        ("platform2", (7150, 480)),
        ("platform3", (7600, 360)),
        ("platform2", (8050, 180)),
        ("platform3", (8500, 360)),
        ("platform2", (9000, 520)),
        ("platform3", (9400, 420)),
        ("platform2", (9800, 300)),
        ("platform3", (10200, 470)),
        ("platform2", (10600, 320)),
        ("platform3", (11000, 180)),
        ("platform2", (11450, 350)),
        ("platform3", (11850, 200)),
        ("platform2", (12200, 420)),
    ]

    for kind, pos in platform_data:
        p = platform(kind)
        p.rect.center = pos
        all_platforms.add(p)

    # ---------- Spikes ----------
    spike_data = [
        ("spikes2", (1000, 650)),
        ("spikes2", (1624, 650)),
        ("spikes2", (2920, 650)),
        ("spikes2", (4120, 650)),
        # ("spikes", (4520, 178)),
        ("spikes2", (6950, 650)),
        ("spikes2", (9000, 650)),
        ("spikes2", (7800, 650)),
        ("spikes2", (10800, 650)),
        ("spikes2", (12000, 650)),
    ]

    for kind, pos in spike_data:
        s = platform(kind)
        s.rect.center = pos
        all_spikes.add(s)

    start = thing("win")
    start.rect.center = (25, 600)
    all_ends.add(start)

    end = thing("win")
    # end.rect.center = (12500, 600)
    end.rect.center = (12500, 600)
    all_ends.add(end)

    if status == 'start':
        orb1 = thing('orb')
        orb1.rect.center =  (250, 250)
        orb2 = thing('orb')
        orb2.rect.center =  (700, 300)
        orb3 = thing('orb')
        orb3.rect.center =  (2720, 330)
        orb4 = thing('orb')
        orb4.rect.center =  (3920, 260)
        orb5 = thing('orb')
        orb5.rect.center =  (4330, 150)
        orb6 = thing('orb')
        orb6.rect.center =  (5920, 160)
        orb7 = thing('orb')
        orb7.rect.center =  (6700, 190)
        orb8 = thing('orb')
        orb8.rect.center =  (8050, 120)
        orb9 = thing('orb')
        orb9.rect.center =  (11000, 120)
        orb10 = thing('orb')
        orb10.rect.center =  (11850, 130)
        all_objects.add(orb1,orb2,orb3,orb4,orb5,orb6,orb7,orb8,orb9,orb10)
    
    else: 
        orb1.rect.center =  (250, 250)
        orb2.rect.center =  (700, 300)
        orb3.rect.center =  (2720, 330)
        orb4.rect.center =  (3920, 260)
        orb5.rect.center =  (4330, 150)
        orb6.rect.center =  (5920, 160)
        orb7.rect.center =  (6700, 190)
        orb8.rect.center =  (8050, 120)
        orb9.rect.center =  (11000, 120)
        orb10.rect.center =  (11850, 130)

def create_level2(status):
    global start, end, orb1, orb2, orb3, orb4, orb5, orb6, orb7, orb8, orb9, orb10

    nero.rect.center = (WINDOW_WIDTH // 2, 600)
    thefloor.rect.center = (WINDOW_WIDTH // 2, 705)

    all_platforms.empty()
    all_spikes.empty()
    all_ends.empty()
    if status == "start":
        all_objects.empty()

    # ---------- Platforms ----------
    platform_data = [
        ("platform3", (450, 520)),
        ("platform3", (700, 380)),
        ("platform3", (950, 250)),
        ("platform2", (1300, 420)),
        ("platform3", (1700, 260)),
        ("platform2", (2100, 470)),
        ("platform3", (2500, 300)),
        ("platform3", (2850, 180)),
        ("platform2", (3250, 380)),
        ("platform3", (3650, 220)),
        ("platform2", (4050, 480)),
        ("platform3", (4450, 280)),
        ("platform2", (4900, 220)),
        ("platform2", (5250, 360)),
        ("platform3", (5650, 210)),
        ("platform2", (6050, 450)),
        ("platform3", (6450, 250)),
        ("platform3", (6850, 150)),
        ("platform2", (7250, 350)),
        ("platform3", (7650, 200)),
        ("platform2", (8050, 420)),
        ("platform3", (8450, 240)),
        ("platform3", (8850, 160)),
        ("platform2", (9250, 340)),
        ("platform3", (9650, 220)),
        ("platform2", (10050, 420)),
        ("platform3", (10450, 200)),
        ("platform3", (10850, 140)),
        ("platform2", (11250, 320)),
        ("platform3", (11650, 180)),
        ("platform2", (12050, 400)),
    ]

    for kind, pos in platform_data:
        p = platform(kind)
        p.rect.center = pos
        all_platforms.add(p)

    # ---------- Spikes ----------
    spike_data = [
        ("spikes2", (1000, 650)),
        ("spikes2", (1800, 650)),
        ("spikes2", (3000, 650)),
        ("spikes2", (4200, 650)),
        ("spikes2", (5400, 650)),
        ("spikes2", (6600, 650)),
        ("spikes2", (7800, 650)),
        ("spikes2", (9000, 650)),
        ("spikes2", (10200, 650)),
        ("spikes2", (11400, 650)),
        ("spikes2", (12200, 650)),

        # Platform spikes
        # ("spikes", (1300, 390)),
        # ("spikes", (1700, 228)),
        # ("spikes", (2850, 148)),
        # ("spikes", (3650, 188)),
        # ("spikes", (4850, 138)),
        # ("spikes", (5650, 178)),
        # ("spikes", (6850, 118)),
        # ("spikes", (8450, 208)),
        # ("spikes", (9650, 188)),
        # ("spikes", (10850, 108)),
    ]

    for kind, pos in spike_data:
        s = platform(kind)
        s.rect.center = pos
        all_spikes.add(s)

    start = thing("win")
    start.rect.center = (25, 600)
    all_ends.add(start)

    end = thing("win")
    end.rect.center = (12350, 600)
    all_ends.add(end)

    if status == "start":
        orb1 = thing("orb")
        orb1.rect.center = (450, 450)

        orb2 = thing("orb")
        orb2.rect.center = (1300, 340)

        orb3 = thing("orb")
        orb3.rect.center = (2500, 220)

        orb4 = thing("orb")
        orb4.rect.center = (3650, 140)

        orb5 = thing("orb")
        orb5.rect.center = (4850, 90)

        orb6 = thing("orb")
        orb6.rect.center = (6050, 390)

        orb7 = thing("orb")
        orb7.rect.center = (7250, 290)

        orb8 = thing("orb")
        orb8.rect.center = (8450, 180)

        orb9 = thing("orb")
        orb9.rect.center = (10050, 360)

        orb10 = thing("orb")
        orb10.rect.center = (11650, 120)

        all_objects.add(
            orb1, orb2, orb3, orb4, orb5,
            orb6, orb7, orb8, orb9, orb10
        )

    else:
        orb1.rect.center = (450, 450)
        orb2.rect.center = (1300, 340)
        orb3.rect.center = (2500, 220)
        orb4.rect.center = (3650, 140)
        orb5.rect.center = (4850, 90)
        orb6.rect.center = (6050, 390)
        orb7.rect.center = (7250, 290)
        orb8.rect.center = (8450, 180)
        orb9.rect.center = (10050, 360)
        orb10.rect.center = (11650, 120)

def render_multiline(text, font, color, surface, x, y, line_spacing=5):
    """Splits text by \n and blits each line down the screen."""
    lines = text.split('\n')
    for line in lines:
        line_surface = font.render(line, True, color)
        surface.blit(line_surface, (x, y))
        # Move the Y coordinate down by the height of the text plus spacing
        y += line_surface.get_height() + line_spacing

def draw_game():
    global uploaded
    uploaded = False
    WINDOW.blit(gamebg, (0, 0))
    all_objects.draw(WINDOW)
    all_ground.draw(WINDOW)
    all_platforms.draw(WINDOW)
    all_characters.draw(WINDOW)
    all_spikes.draw(WINDOW)
    all_ends.draw(WINDOW)
    score_text = font.render(f"score: {score}", True, (255, 255, 255))
    WINDOW.blit(score_text, (20, 60))
    quit_text = font.render("press esc to quit", True, (255, 255, 255))
    WINDOW.blit(quit_text, (20, 20))
    timer_text = font.render(f"{int(timer)} seconds passed!", True, (255, 255, 255))
    WINDOW.blit(timer_text, (20, 90))
    deaths_text = font.render(f"{deaths} deaths", True, (255, 255, 255))
    WINDOW.blit(deaths_text, (20, 120))

def draw_menu():
    global deaths
    WINDOW.blit(mainbg, (0, 0))

    title_text = title_font.render("JUMPSONA", True, (255, 255, 255))
    title_rect = title_text.get_rect(center=(WINDOW_WIDTH // 2, 120))
    WINDOW.blit(title_text, title_rect)

    shadow = title_font.render("JUMPSONA", True, (0, 0, 0))
    shadow_rect = shadow.get_rect(center=(WINDOW_WIDTH // 2 + 4, 124))
    WINDOW.blit(shadow, shadow_rect)

    all_buttons.draw(WINDOW)
    deaths = 0
    
def draw_help():
    WINDOW.blit(bg, (0, 0))
    tutorial = font.render("press esc to return to menu", True, (13, 11, 47))
    WINDOW.blit(tutorial, (20, 20))
    howtoplay = ("progress to the end of the stages whilst trying to\ncollect orbs to increase your score\nas quickly as you can without dying over 10 times!\n\ntry to beat your highscore and compete with\nother players on your local network")
    render_multiline(howtoplay, font, (13, 11, 47), WINDOW, 20, 100)
    

def draw_settings():
    global events
    WINDOW.blit(bg, (0, 0))
    tutorial = ("press esc to return to menu\ncontrols")
    render_multiline(tutorial, font, (13, 11, 47), WINDOW, 20, 20)
    # pygame_widgets.update(events)
    left_text = font.render(f"Left: {pygame.key.name(controls['left'])}", True, (0, 0, 0))
    right_text = font.render(f"Right: {pygame.key.name(controls['right'])}", True, (0, 0, 0))
    jump_text = font.render(f"Jump: {pygame.key.name(controls['jump'])}", True, (0, 0, 0))

    WINDOW.blit(left_text, (100, 150))
    WINDOW.blit(right_text, (100, 220))
    WINDOW.blit(jump_text, (100, 290))
    
    # for box in all_textbox:
    #     box.draw()
    #     box.update(event)

def draw_win():
    global uploaded
    WINDOW.blit(gamewinbg, (0, 0))
    tutorial = font.render("press esc to return to menu", True, (255, 255, 255))
    WINDOW.blit(tutorial, (20, 20))
    final_score = max(0, (score-deaths)+max(0, 50-timer))+1

    win_text = f"CONGRATULTIONS!\nyou beat level: {game_difficulty}!.\n orbs collected: {score}\n time elapsed: {int(timer)} seconds \n deaths: {deaths}\n final score:{final_score}"
    render_multiline(win_text, font, (255, 255, 255), WINDOW, 50, 100)

    label = font.render("Enter your name:", True, (255,255,255))
    WINDOW.blit(label, (300,450))

    name_box.show()
    name_box.draw()

    # Submit button
    pygame.draw.rect(WINDOW, (20,120,20), submit_rect)
    pygame.draw.rect(WINDOW, (255,255,255), submit_rect, 3)

    button_text = font.render("SUBMIT SCORE", True, (255,255,255))
    button_rect = button_text.get_rect(center=submit_rect.center)
    WINDOW.blit(button_text, button_rect)

    if uploaded:
        success = font.render("Score submitted!", True, (255,255,0))
        WINDOW.blit(success, (360,650))

def draw_gameover():
    WINDOW.blit(gameoverbg, (0, 0))
    lose_text = f"you've lose all your lives...\n\norbs collected: {score}\n time elapsed: {int(timer)} seconds\n\npress R to try again\npress esc to return to menu"
    render_multiline(lose_text, font, (255, 255, 255), WINDOW, 50, 100)

def load_leaderboard():
    global easy_scores, hard_scores, leaderboard_error

    try:
        response = requests.get(f"{SERVER}/leaderboard", timeout=2)
        leaderboard = response.json()

        easy_scores = leaderboard["easy"]
        hard_scores = leaderboard["hard"]

    except Exception as e:
        leaderboard_error=str(e)

def draw_leaderboard():
    WINDOW.blit(bg, (0,0))

    title = font.render("press esc to return", True, (0,0,0))
    WINDOW.blit(title, (20,20))

    easy_title = font.render("EASY", True, (0,0,255))
    hard_title = font.render("HARD", True, (255,0,0))

    WINDOW.blit(easy_title, (150,70))
    WINDOW.blit(hard_title, (650,70))

    if leaderboard_error:
        print(leaderboard_error)
        text = font.render('connection failed', True, (255, 0, 0))
        WINDOW.blit(text, (40, 120))
        return

    y = 120
    for i, (player, score) in enumerate(easy_scores):
        text = font.render(f"{i+1}. {player} {score:.1f}", True, (0,0,0))
        WINDOW.blit(text, (80, y))
        y += 35

    y = 120
    for i, (player, score) in enumerate(hard_scores):
        text = font.render(f"{i+1}. {player} {score:.1f}", True, (0,0,0))
        WINDOW.blit(text, (580, y))
        y += 35

class button(pygame.sprite.Sprite):
    def __init__(self, name, text, x, y, width, height, base_color, hover_color):
        super().__init__()
        self.name=name
        self.text = text
        self.base_color = base_color
        self.hover_color = hover_color
        self.current_color = base_color
        self.rect = pygame.Rect(x, y, width, height)
        self.image = pygame.Surface((width, height), pygame.SRCALPHA)
        self.image.fill(self.current_color)
        self.text_surf = font.render(text, True, (255, 255, 255))
        self.text_rect = self.text_surf.get_rect(center=(width // 2, height // 2))
        self.image.blit(self.text_surf, self.text_rect)

    def update(self, event=None):
        global game_state, timer, last_tick, game_difficulty, uploaded
        mouse_pos = pygame.mouse.get_pos()
        hovered = self.rect.collidepoint(mouse_pos)
        target_color = self.hover_color if hovered else self.base_color
        if target_color != self.current_color:
            self.current_color = target_color
            self.image.fill(self.current_color)
            self.image.blit(self.text_surf, self.text_rect)

        if event and event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                game_state = self.name 
                if self.name == "leaderboard":
                    load_leaderboard()
                elif self.text=="EASY": 
                    game_difficulty = "easy"
                    create_level1('start')
                    uploaded = False
                    name_box.setText("")
                    
                elif self.text=="HARD":
                    game_difficulty = "hard"
                    create_level2('start')

                    uploaded = False
                    name_box.setText("")

                timer = 0
                last_tick = pygame.time.get_ticks()

lb_button = button('leaderboard',"LEADERBOARD", x=300, y=250, width=200, height=50, base_color=(9, 9, 46), hover_color=(34, 34, 87)) # Create ONCE
lb_button.rect.center = (500, 375)
play_button = button('game',"EASY", x=300, y=250, width=200, height=50, base_color=(9, 9, 46), hover_color=(34, 34, 87)) # Create ONCE
play_button.rect.center = (500, 225)
play_button2 = button('game',"HARD", x=300, y=250, width=200, height=50, base_color=(9, 9, 46), hover_color=(34, 34, 87)) # Create ONCE
play_button2.rect.center = (500, 300)
help_button = button('help',"HOW TO PLAY", x=300, y=250, width=200, height=50, base_color=(9, 9, 46), hover_color=(34, 34, 87)) # Create ONCE
help_button.rect.center = (500, 450)
settings_button = button('settings',"SETTINGS", x=300, y=250, width=200, height=50, base_color=(9, 9, 46), hover_color=(34, 34, 87)) # Create ONCE
settings_button.rect.center = (500, 525)
all_buttons.add(play_button,play_button2, help_button, settings_button, lb_button)

# Main game loop
def main_game_loop():
    global on_ground, vel_y, game_state, score, events, timer, last_tick, deaths, end, left, right, up, waiting_for, uploaded
    # mouse_pos = pygame.mouse.get_pos()
    # left_click = False
    looping = True
    while looping:
        # Handle events
        events = pygame.event.get()
        if game_state == "game_finished":
            pygame_widgets.update(events)
        else:
            name_box.hide()

        for event in events:
            
            if event.type == pygame.QUIT:
                looping = False
            elif game_state == "menu":
                all_buttons.update(event)
            elif keys[pygame.K_ESCAPE]:
                game_state="menu"
                score =0
            elif game_state == "settings":
                if event.type == pygame.MOUSEBUTTONDOWN:
                    x, y = event.pos

                    if 100 <= x <= 300 and 150 <= y <= 180:
                        waiting_for = "left"

                    elif 100 <= x <= 300 and 220 <= y <= 250:
                        waiting_for = "right"

                    elif 100 <= x <= 300 and 290 <= y <= 320:
                        waiting_for = "jump"
                if waiting_for is not None and event.type == pygame.KEYDOWN:
                    controls[waiting_for] = event.key
                    waiting_for = None

            elif game_state == "game_finished":
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if submit_rect.collidepoint(event.pos) and not uploaded:
                        player_name = name_box.getText().strip()[:20]
                        if player_name == "":
                            player_name = "anonymous"
                        final_score = max(
                            0,
                            (score-deaths)+max(0,50-timer)
                        ) + 1
                        data = {
                            "player": player_name,
                            "level": game_difficulty,
                            "score": score,
                            "deaths": deaths,
                            "time": timer,
                            "final_score": final_score
                        }
                        try:
                            requests.post(
                                f"{SERVER}/submit",
                                json=data,
                                timeout=2
                            )

                            uploaded = True

                        except Exception as e:
                            print(e)
        
        keys = pygame.key.get_pressed()
        
        # Game logic and processing goes here
        # This is where you would update character positions, check collisions, etc.

        # Render elements of the game
        WINDOW.fill(BACKGROUND_COLOR) # Fill the background with a color
        
        # Drawing commands go here (e.g., drawing shapes, images)
        #bro fix this im crying
        if game_state == "menu":
            draw_menu()
        elif game_state == "game":
            if deaths ==10: 
                game_state="game_over"
            draw_game()
            # Apply gravity every frame
            vel_y += gravity
            nero.rect.y += vel_y

            # Assume we're in the air until collision proves otherwise
            on_ground = False
            if nero.rect.colliderect(end.rect): game_state="game_finished"
            points = pygame.sprite.spritecollide(nero, all_objects, True, pygame.sprite.collide_mask) # 'True' removes collided enemies
            if points: score+=1
            hits =  pygame.sprite.spritecollide(nero, all_spikes, False, pygame.sprite.collide_mask)
            if hits:
                # game_state = "game_over"
                if game_difficulty == "easy": create_level1('continue')
                else: create_level2('continue')
                deaths +=1

            for sprite in all_platforms:
                if nero.rect.colliderect(sprite.rect):
                    if vel_y > 0 and nero.rect.bottom - vel_y <= sprite.rect.top:
                        nero.rect.bottom = sprite.rect.top
                        vel_y = 0
                        on_ground = True
            
            if nero.rect.bottom >= thefloor.rect.top:
                nero.rect.bottom = thefloor.rect.top
                vel_y = 0
                on_ground = True
            
            for sprite in itertools.chain(all_platforms, all_objects, all_spikes, all_ends):
                # if 0 <= self.rect.x <= WINDOW_WIDTH-self.image.get_width() and 0 <= self.rect.y <= 600:
                if keys[controls["left"]] and nero.rect.left>=start.rect.right:
                    sprite.rect.x += speed
                if keys[controls["right"]]:
                    sprite.rect.x -= speed

            all_objects.update()
            all_characters.update()
            all_platforms.update()

        elif game_state == "game_over": 
            draw_gameover()
            if keys[pygame.K_r]:
                score =0
                deaths =0 
                timer=0
                game_state="game"
        elif game_state == "game_finished": draw_win()
        elif game_state=="help": draw_help()
        elif game_state=="settings":
            # left_key = input1.getText()
            # right_key = input2.getText()
            # jump_key = input3.getText()
            draw_settings()
        elif game_state=="leaderboard": draw_leaderboard()

        # Update the display
    
        pygame.display.update()
        
        # Control the frame rate
        fpsClock.tick(FPS)

    # Quit Pygame and exit the system when the loop ends
    pygame.quit()

if __name__ == "__main__":
    main_game_loop()
    sys.exit()