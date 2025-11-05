from pgzero.actor import Actor
from pgzero.keyboard import keyboard  
from pgzero.clock import clock

class Mouse:
    def __init__(self, x, y, patrol_range):
        self.actor = Actor('mouse_idle_right', anchor=('center', 'center'))
        self.actor.pos = x, y
        self.patrol_range = patrol_range
        self.direction = 1
        self.speed = 2
        
        # Animation system
        self.animations = {
            'idle_right': ['mouse_idle_right'],
            'idle_left': ['mouse_idle_left'],
            'move_right': ['mouse_walk_a_right', 'mouse_walk_b_right'],
            'move_left': ['mouse_walk_a_left', 'mouse_walk_b_left']
        }
        self.current_frame = 0
        self.animation_timer = 0
        self.animation_speed = 10
    
    def update(self):
        # Patrol movement
        self.actor.x += self.speed * self.direction
        
        # Change direction at patrol boundaries
        if self.actor.x <= self.patrol_range[0]:
            self.direction = 1
            if self.speed > 0:  # Só parar se ainda estiver se movendo
                self.actor.image = self.animations['idle_right'][0]
                self.speed = 0
                clock.schedule_unique(self.resume_patrol, 1.0)
            # Garantir que não passe do limite
            self.actor.x = self.patrol_range[0]
            
        elif self.actor.x >= self.patrol_range[1]:
            self.direction = -1
            if self.speed > 0:  # Só parar se ainda estiver se movendo
                self.actor.image = self.animations['idle_left'][0] 
                self.speed = 0
                clock.schedule_unique(self.resume_patrol, 1.0)
            # Garantir que não passe do limite
            self.actor.x = self.patrol_range[1]
        
        # Update animation (só se estiver se movendo)
        if self.speed > 0:
            self.animation_timer += 1
            if self.animation_timer >= self.animation_speed:
                self.animation_timer = 0
                if self.direction == -1:
                    frames = self.animations['move_left']
                else:
                    frames = self.animations['move_right']
                self.current_frame = (self.current_frame + 1) % len(frames)
                self.actor.image = frames[self.current_frame]

    def resume_patrol(self):
        self.speed = 2