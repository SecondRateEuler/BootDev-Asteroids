from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS

import pygame, random
from circleshape import CircleShape
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    
    def update(self, dt):
        self.position += self.velocity * dt
    
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        
        log_event("asteroid_split")

        rand_angle = random.uniform(20, 50)
        vel_1 = self.velocity.rotate(rand_angle)
        vel_2 = self.velocity.rotate(-rand_angle)
        new_rad = self.radius - ASTEROID_MIN_RADIUS
        
        ast_1 = Asteroid(self.position.x, self.position.y, new_rad)
        ast_1.velocity = vel_1 * 1.2

        ast_2 = Asteroid(self.position.x, self.position.y, new_rad)
        ast_2.velocity = vel_2 * 1.2