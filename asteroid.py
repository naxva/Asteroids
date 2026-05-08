from logger import log_event
import pygame
import random
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(
            screen,
            "white",
            self.position,
            self.radius,
            LINE_WIDTH
        )

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        x, y = self.position
        velocity = self.velocity
        radius = self.radius
        self.kill()
        if radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        rand_angle = random.uniform(20, 50)
        first_angle = velocity.rotate(rand_angle)
        second_angle = velocity.rotate(-rand_angle)
        new_radius = radius - ASTEROID_MIN_RADIUS
        first_asteroid = Asteroid(x, y, new_radius)
        second_asteroid = Asteroid(x, y, new_radius)

        first_asteroid.velocity = first_angle * 1.2
        second_asteroid.velocity = second_angle * 1.2


