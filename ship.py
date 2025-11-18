import pygame

class Ship:
    """ A class to manage the ship"""
    def __init__(self, ai_game):
        self.screen = ai_game.screen
        self.screen_rect = ai_game.screen.get_rect()

        #load the ship image and get its react
        first_image = pygame.image.load('image/ship.bmp')
       #Rotate the Ship 90 degree couter clock
        self.image = pygame.transform.rotate(first_image, -90)

        self.rect = self.image.get_rect()



        # start each new ship at the bottom center of the screen. 
        self.rect.midleft = self.screen_rect.midleft


    def blitme(self):
        """Draw the ship at the current location"""
        self.screen.blit(self.image, self.rect)


