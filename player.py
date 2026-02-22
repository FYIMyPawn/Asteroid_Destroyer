import pygame
import constants
from circleshape import CircleShape
from shot import Shot

class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, constants.PLAYER_RADIUS)
        self.rotation = 0
        self.timer = 0

    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), constants.LINE_WIDTH)

    def rotate(self, delta_time):
        self.rotation = self.rotation + (constants.PLAYER_ROTATION_SPEED * delta_time)

    def update(self, delta_time):
        keys = pygame.key.get_pressed()
        self.timer -= delta_time
        if keys[pygame.K_a]:
            self.rotate(delta_time * -1)
        if keys[pygame.K_d]:
            self.rotate(delta_time)
        if keys[pygame.K_w]:
            self.movement(delta_time)
        if keys[pygame.K_s]:
            self.movement(delta_time * -1)
        if keys[pygame.K_SPACE]:
            if self.timer <= 0:
                self.shoot()
                self.timer = constants.PLAYER_SHOOT_COOLDOWN_SECONDS

    def movement(self, delta_time):
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * constants.PLAYER_MOVEMENT_SPEED * delta_time
        self.position += rotated_with_speed_vector

    def shoot(self):
        shot = Shot(self.position.x, self.position.y, constants.SHOT_RADIUS)
        shot_vector = pygame.Vector2(0, 1)
        aiming_vector = shot_vector.rotate(self.rotation)
        aiming_with_speed_vector = aiming_vector * constants.PLAYER_SHOOT_SPEED
        shot.velocity = aiming_with_speed_vector
