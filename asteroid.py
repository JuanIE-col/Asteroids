from circleshape import *
from constants import *
from pygame import  *
from logger import log_state,log_event
import random


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.x = x
        self.y = y
    def draw(self,screen):
        pygame.draw.circle(screen,"white",self.position,self.radius,LINE_WIDTH)
    def update(self,dt):
        self.position += self.velocity * dt
    def split(self):
        self.kill()
        if self.radius < ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            ran_angle = random.uniform(20,50)
            new_vel = self.velocity.rotate(ran_angle)
            new_vel2 = self.velocity.rotate(-ran_angle) 
            new_asteroid1 = Asteroid(self.position.x, self.position.y,self.radius - ASTEROID_MIN_RADIUS)
            new_asteroid2 = Asteroid(self.position.x,self.position.y, self.radius - ASTEROID_MIN_RADIUS)
            new_asteroid1.velocity = new_vel * 1.2
            new_asteroid2.velocity = new_vel2 *1.2
