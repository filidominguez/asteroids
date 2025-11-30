import pygame, random
from logger import log_event
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS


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
        angle = random.uniform(20, 50)
        vel1 = self.velocity.rotate(angle)
        vel2 = self.velocity.rotate(-angle)
        vel1 = vel1 * 1.2
        vel2 = vel2 * 1.2
        pos = self.position
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        asteroid1 = Asteroid(pos.x, pos.y, new_radius)
        asteroid2 = Asteroid(pos.x, pos.y, new_radius)

        
        asteroid1.velocity = vel1
        asteroid2.velocity = vel2

        