from circleshape import CircleShape
import pygame
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def split(self) -> None:
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle = random.uniform(20, 50)
        split_asteroid_radius = self.radius - ASTEROID_MIN_RADIUS
        split_asteroid1 = Asteroid(self.position.x, self.position.y, split_asteroid_radius)
        split_asteroid2 = Asteroid(self.position.x, self.position.y, split_asteroid_radius)
        split_asteroid1.velocity = self.velocity.rotate(angle) * 1.2
        split_asteroid2.velocity = self.velocity.rotate(-angle) * 1.2