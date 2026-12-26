
from circleshape import CircleShape
import pygame
from logger import log_event
import random

from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(
            surface=screen,
            color="white",
            radius=self.radius,
            center=self.position,
            width=LINE_WIDTH
        )

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt


    def split(self) -> None:
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS :
            return
        else:
            log_event("asteroid_split")
            # Generate new angle betweeen 20 and 50 degrees
            new_angle = random.uniform(20, 50)
            new_asteroid_movement = self.velocity.rotate(new_angle)
            new_asteroid_movement_opposite = self.velocity.rotate(-new_angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS

            new_asteroid = Asteroid(self.position.x, self.position.y, new_radius)
            new_asteroid_opposite  = Asteroid(self.position.x, self.position.y, new_radius)
            new_asteroid.velocity = new_asteroid_movement * 1.2
            new_asteroid_opposite.velocity = new_asteroid_movement_opposite * 1.2
