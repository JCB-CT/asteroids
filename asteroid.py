import pygame
from circleshape import *
from constants import *
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", (self.position.x,self.position.y), self.radius)

    def update(self, dt):
        self.position += self.velocity * dt/3

    def split(self):
        oldradius = self.radius
        self.kill()
        if oldradius <= ASTEROID_MIN_RADIUS:
            return
        else:
            angle = random.uniform(20, 50)
            v1 = self.velocity.rotate(angle)
            v2 = self.velocity.rotate(-angle)
            radius = oldradius - ASTEROID_MIN_RADIUS
            asteroid1 = Asteroid(self.position.x, self.position.y, radius)
            asteroid2 = Asteroid(self.position.x, self.position.y, radius)
            asteroid1.velocity = v1 * 1.2
            asteroid2.velocity = v2 * 1.2
            