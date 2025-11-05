from pgzero.actor import Actor
from pgzero.keyboard import keyboard  
from pgzero.clock import clock

class Alien:
    def __init__(self):
        self.actor = Actor('alien')
        self.actor.pos = 100, 56
        
        self.state = 'normal'
        self.facing = 'right'
        self.is_jumping = False
        self.velocity_y = 0
        
        self.animations = {
            'idle_right': ['alien', 'alien_idle_right'],
            'idle_left': ['alien', 'alien_idle_left'],
            'walk_right': ['alien_walk_a_right', 'alien_walk_b_right'],
            'walk_left': ['alien_walk_a_left', 'alien_walk_b_left'],
            'hurt_right': ['alien_hurt_right'],
            'hurt_left': ['alien_hurt_left'],
            'jump_right': ['alien_jump_right'],
            'jump_left': ['alien_jump_left']
        }
        self.current_animation = 'idle_right'
        self.animation_frame = 0
        self.animation_timer = 0
        self.jump_force = -15
        
        self.animation_speeds = {
            'idle_right': 30,
            'idle_left': 30,
            'walk_right': 12,
            'walk_left': 12,
            'hurt_right': 10,
            'hurt_left': 10,
            'jump_right': 15,
            'jump_left': 15
        }
    
    def handle_input(self, sounds):
        if self.state == 'hurt':
            return
        if keyboard.left:
            self.actor.x -= 5
            self.facing = 'left'
            if not self.is_jumping:
                self.set_state('walking')
        elif keyboard.right:
            self.actor.x += 5
            self.facing = 'right'
            if not self.is_jumping:
                self.set_state('walking')
        else:
            if not self.is_jumping:
                self.set_state('normal')
        
        if keyboard.space and not self.is_jumping:
            self.velocity_y = self.jump_force
            self.is_jumping = True
            self.set_state('jump')
            sounds.jump.play()
        
    def apply_physics(self, width, height, gravity, platforms, sounds):
        self.velocity_y += gravity
        self.actor.y += self.velocity_y
        
        self.is_jumping = True
        for platform in platforms:
            if (self.actor.colliderect(platform.rect) and 
                self.velocity_y > 0 and 
                self.actor.bottom > platform.rect.top and
                self.actor.bottom - self.velocity_y <= platform.rect.top):
                self.actor.bottom = platform.rect.top
                self.velocity_y = 0
                self.is_jumping = False
                if self.state == 'jump':
                    self.set_state('normal')
        
        if self.actor.bottom > height:
            self.actor.bottom = height
            self.velocity_y = 0
            self.is_jumping = False
            if self.state == 'jump':
                self.set_state('normal')
            self.take_damage(sounds)
                
        if self.actor.left < 0:
            self.actor.left = 0
        if self.actor.right > width:
            self.actor.right = width
        if self.actor.top < 0:
            self.actor.top = 0
            self.velocity_y = 0
    
    def set_state(self, new_state):
        if self.state != new_state:
            self.state = new_state
            self.animation_frame = 0
            self.animation_timer = 0
            
            if new_state == 'walking':
                if self.facing == 'left':
                    self.current_animation = 'walk_left'
                else:
                    self.current_animation = 'walk_right'
            elif new_state == 'jump':
                if self.facing == 'left':
                    self.current_animation = 'jump_left'
                else:
                    self.current_animation = 'jump_right'
            elif new_state == 'hurt':
                if self.facing == 'left':
                    self.current_animation = 'hurt_left'
                else:
                    self.current_animation = 'hurt_right'
            else:
                if self.facing == 'left':
                    self.current_animation = 'idle_left'
                else:
                    self.current_animation = 'idle_right'
    
    def update_animation(self):
        self.animation_timer += 1
        
        animation_speed = self.animation_speeds[self.current_animation]
        
        if self.animation_timer >= animation_speed:
            self.animation_timer = 0
            
            frames = self.animations[self.current_animation]
            self.animation_frame = (self.animation_frame + 1) % len(frames)
            self.actor.image = frames[self.animation_frame]
    
    def update(self, width, height, sounds, gravity=0.5, platforms=[], enemies=[]):
        if self.state != 'hurt':
            if keyboard.left:
                self.facing = 'left'
            elif keyboard.right:
                self.facing = 'right'
            
            current_direction = 'left' if self.facing == 'left' else 'right'
            if (self.state == 'walking' and 
                current_direction not in self.current_animation):
                if self.facing == 'left':
                    self.current_animation = 'walk_left'
                else:
                    self.current_animation = 'walk_right'
                self.animation_frame = 0
        
        self.handle_input(sounds)
        self.apply_physics(width, height, gravity, platforms, sounds=sounds)
        self.update_animation()
        for enemy in enemies:
            if self.actor.colliderect(enemy.actor):
                self.take_damage(sounds)
    
    def take_damage(self, sounds):
        if self.state != 'hurt':
            self.state = 'hurt'
            if self.facing == 'left':
                self.current_animation = 'hurt_left'
            else:
                self.current_animation = 'hurt_right'
            self.animation_frame = 0
            self.animation_timer = 0
            self.actor.pos = 100, 300
            self.velocity_y = 0
            sounds.sfx_hurt.play()
            clock.schedule_unique(self.back_to_normal, 1.0)   
    
    def back_to_normal(self):
        self.state = 'normal'
        if self.facing == 'left':
            self.current_animation = 'idle_left'
        else:
            self.current_animation = 'idle_right'
        self.animation_frame = 0
    
    def draw(self):
        self.actor.draw()