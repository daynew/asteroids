from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event
import pygame
import random


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float):
        super().__init__(x, y, radius)

    def draw(self, screen) -> None:
        pygame.draw.circle(screen, "white", self.position,
                           self.radius, LINE_WIDTH)

    def update(self, dt) -> None:
        self.position += self.velocity * dt

    def split(self) -> None:
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle_change = random.uniform(20, 50)
        velocity_a = self.velocity.rotate(angle_change) * 1.2
        velocity_b = self.velocity.rotate(angle_change * -1) * 1.2
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        x = self.position[0]
        y = self.position[1]
        asteroid_a = Asteroid(x, y, new_radius)
        asteroid_a.velocity = velocity_a
        asteroid_b = Asteroid(x, y, new_radius)
        asteroid_b.velocity = velocity_b
