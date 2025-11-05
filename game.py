from pygame import Rect
from alien import Alien
from mouse import Mouse

# Game constants
WIDTH = 2000
HEIGHT = 1000
MAP_WIDTH = 2000
MAP_HEIGHT = 1000
TITLE = "Mice on Earth"
GRAVITY = 0.8

class Platform:
    def __init__(self, x, y, width, height):
        self.rect = Rect(x, y, width, height)
    
    def draw(self):
        screen.draw.filled_rect(self.rect, (100, 50, 20))

class Goal:
    def __init__(self, x, y):
        self.actor = Actor('goal_flag')
        self.actor.pos = x, y
    
    def draw(self):
        self.actor.draw()

class Game:
    def __init__(self):
        self.state = 'menu'
        self.music_on = True
        self.alien = Alien()
        self.map_width = MAP_WIDTH
        self.map_height = MAP_HEIGHT  
        self.goal = Goal(1850, 870)
        self.platforms = [
            Platform(0, 900, 800, 100),
            Platform(900, 800, 200, 20),
            Platform(1200, 730, 150, 20),
            Platform(1000, 500, 180, 20),
            Platform(1250, 600, 220, 20),
            Platform(1350, 400, 220, 20),
            Platform(1700, 900, 300, 100)
        ]

        self.enemies = [
            Mouse(1000, 470, (1010, 1180)),  
            Mouse(1200, 700, (1210, 1340)),    
        ]
        
        if self.music_on:
            music.play('background')
    
    def toggle_music(self):
        self.music_on = not self.music_on
        if self.music_on:
            music.play('background')
        else:
            music.stop()
    
    def draw_menu(self):
        screen.clear()
        screen.draw.text("MICE ON EARTH", centerx=WIDTH//2, centery=150, fontsize=60, color="white")
        
        screen.draw.filled_rect(Rect(WIDTH//2-100, 250, 200, 50), (0, 100, 200))
        screen.draw.text("START GAME", centerx=WIDTH//2, centery=275, fontsize=30, color="white")
        
        music_text = "MUSIC: ON" if self.music_on else "MUSIC: OFF"
        screen.draw.filled_rect(Rect(WIDTH//2-100, 320, 200, 50), (0, 150, 100))
        screen.draw.text(music_text, centerx=WIDTH//2, centery=345, fontsize=30, color="white")
        
        screen.draw.filled_rect(Rect(WIDTH//2-100, 390, 200, 50), (200, 50, 50))
        screen.draw.text("QUIT", centerx=WIDTH//2, centery=415, fontsize=30, color="white")

    def draw_tutorial(self):
        screen.draw.text("Move: A/D ou </>", (WIDTH - 200, HEIGHT - 80), fontsize=20, color="white")
        screen.draw.text("Jump: SPACE", (WIDTH - 200, HEIGHT - 50), fontsize=20, color="white")
    
    def update(self):
        if self.state == 'game':
            self.alien.update(width=self.map_width, height=self.map_height, 
                            sounds=sounds, gravity=GRAVITY, platforms=self.platforms, enemies=self.enemies)
            
            for self.mouse in self.enemies:
                self.mouse.update()
            
            if self.alien.actor.colliderect(self.goal.actor):
                self.state = 'win'
    
    def draw(self):
        if self.state == 'menu':
            self.draw_menu()
        elif self.state == 'win':
            screen.draw.text("VICTORY!", centerx=WIDTH//2, centery=HEIGHT//2, fontsize=80, color="gold")
        else:
            screen.clear()
            screen.fill((135, 206, 235))
            
            bg1_width = images.background_1.get_width()
            bg1_height = images.background_1.get_height()

            for x in range(0, WIDTH, bg1_width):
                for y in range(0, HEIGHT, bg1_height):
                    screen.blit('background_1', (x, y))

            bg2_width = images.background_2.get_width()
            bg2_height = images.background_2.get_height()

            start_y = HEIGHT - bg2_height

            for x in range(0, WIDTH, bg2_width):
                screen.blit('background_2', (x, start_y))

            for platform in self.platforms:
                screen.draw.filled_rect(
                    Rect(platform.rect.x, 
                        platform.rect.y,
                        platform.rect.width, platform.rect.height),
                    (100, 50, 20)
                )

            self.goal.actor.draw()

            self.alien.actor.draw()

            for self.mouse in self.enemies:
                self.mouse.actor.draw()

            self.draw_tutorial()
    
    def on_mouse_down(self, pos):
        if self.state == 'menu':
            if WIDTH//2-100 <= pos[0] <= WIDTH//2+100 and 250 <= pos[1] <= 300:
                self.state = 'game'
                sounds.click.play()
            
            elif WIDTH//2-100 <= pos[0] <= WIDTH//2+100 and 320 <= pos[1] <= 370:
                self.toggle_music()
                sounds.click.play()
            
            elif WIDTH//2-100 <= pos[0] <= WIDTH//2+100 and 390 <= pos[1] <= 440:
                quit()

game = Game()

def update():
    game.update()

def draw():
    game.draw()

def on_mouse_down(pos):
    game.on_mouse_down(pos)