from circleshape import CircleShape
from constants import *
from shot import Shot
import pygame

class Player(CircleShape):
    def __init__(self, x, y, shoot_cooldown_sec):
        CircleShape.__init__(self, x, y, PLAYER_RADIUS)
        
        self.rotation = 0

        self.shoot_cooldown_sec = 0

    # in the Player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right

        return [a, b, c]

    def draw(self, screen):
        my_result = self.triangle()
        pygame.draw.polygon(screen, "white", my_result, LINE_WIDTH)

    def rotate(self, dt):
        self.rotation = PLAYER_TURN_SPEED * dt

    def update(self, dt):
        self.shoot_cooldown_sec -= dt
        keys = pygame.key.get_pressed()
        
        if keys[pygame.K_a]:
            my_val = dt - 1;
            self.rotate(my_val) 
        if keys[pygame.K_d]: 
            my_val = dt + 1; self.rotate(my_val) 
        if keys[pygame.K_s]:
            my_val = dt -1
            self.move(my_val)
        if keys[pygame.K_w]:
            my_val = dt + 1
            self.move(my_val)
        if keys[pygame.K_SPACE]:
            self.shoot()

    def move(self, dt):
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector

    def shoot(self):
        if self.shoot_cooldown_sec < 0:
            my_shoot = Shot(self.position.x, self.position.y, self.radius)
        
            my_shoot.velocity = pygame.Vector2(0, 1).rotate(self.rotation) * PLAYER_SHOOT_SPEED
            
            self.shoot_cooldown_sec = PLAYER_SHOOT_COOLDOWN_SECONDS
