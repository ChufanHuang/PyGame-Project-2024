import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Game settings
SCREEN_WIDTH = 800 # x-axis, max value for position for player and any obstacle!
SCREEN_HEIGHT = 400 # y-axis, max value for position for player and obstacle!
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
FPS = 60 # frame per seconds -> how fast our game is. do not change this!

# Button settings
BUTTON_WIDTH, BUTTON_HEIGHT = 200, 50
button_color = (0, 0, 0)  # Black color for the button
button_text_color = (255, 255, 255)  # White color for the text
font = pygame.font.Font(None, 36)

# Calculate position to center the button horizontally and in the middle of the top third vertically
button_x = SCREEN_WIDTH // 2 - BUTTON_WIDTH // 2
button_y = SCREEN_HEIGHT // 2 - BUTTON_HEIGHT // 2
button_rect = pygame.Rect(button_x, button_y, BUTTON_WIDTH, BUTTON_HEIGHT)
button_text = font.render("Retry Nana?", True, button_text_color)

# Calculate position of button text
text_x = button_rect.x + (BUTTON_WIDTH - button_text.get_width()) // 2
text_y = button_rect.y + (BUTTON_HEIGHT - button_text.get_height()) // 2

# Screen setup
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT)) # basically setting up the size of the window that will open once we start the game
pygame.display.set_caption("Help Grandma run to her cookie!")
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Nana's Sweet Adventure")

# Load background image
background_image = pygame.image.load("Files/background.png").convert_alpha()
background_image = pygame.transform.scale(background_image, (SCREEN_WIDTH, SCREEN_HEIGHT))

# Defining all classes from the UML
class Game:
    def __init__(self):
        self.game_active = True
        self.level = 1
        self.velocity = 4
        self.timer = 10 * FPS
        self.obstacle_timer = 0
        self.obstacle_delay = FPS * 15
        self.max_obstacles = 1
        self.player = Player("Player1")
        self.obstacles = []

    def spawn_obstacle(self):
        if len(self.obstacles) < self.max_obstacles:
            new_obstacle = random.choice([Cat(), Bat(), Table()])
            self.obstacles.append(new_obstacle)
            self.obstacle_timer = 0 
    
    def update(self):
        # Increment the timer each frame
        self.obstacle_timer += 1
        # Check if enough time has passed to spawn a new obstacle
        if self.obstacle_timer >= self.obstacle_delay:
            self.spawn_obstacle()  # Spawn new obstacle

    def start_game(self):
        self.game_active = True
        self.level = 1
        self.velocity = 5
        self.timer = 10 * FPS

    def update_game_speed(self):
        self.velocity += 1  # Increase speed after each level

    def check_collision(self):
        for obstacle in self.obstacles:
            if self.player.rect.colliderect(obstacle.rect):
                return True
        return False

    def game_over(self):
        self.game_active = False

    def level_complete(self):
        # Check if the player has completed all 5 speed increases (aka 5 sublevels)
        return self.level > 5  # Assuming level 5 is the final sublevel

    def display_level_board(self):
        font = pygame.font.Font(None, 30)
        text = font.render(f"Round: {self.level}/5", True, BLACK)
        screen.blit(text, (10, 10))

    def display_timer(self):
        # Display the countdown timer in seconds
        font = pygame.font.Font(None, 30)
        time_left = self.timer // FPS  # Convert frames to seconds
        timer_text = font.render(f"Time left: {time_left}s", True, BLACK)
        screen.blit(timer_text, (SCREEN_WIDTH - 150, 10))

class Player:
    def __init__(self, name):
        self.name = name
        self.position_x = 30 # here is the topleft point of a square on x-axis (<----->)
        self.position_y = SCREEN_HEIGHT - 200 # here is the topleft point of a square on y-axis (up n down)
        self.image_standing = pygame.image.load("Files/grandma_run.png").convert_alpha()  # Load player image
        self.image_standing = pygame.transform.scale(self.image_standing, (190, 190)) 
        self.image = self.image_standing
        self.image_ducking = pygame.image.load("Files/granny_duck.png").convert_alpha()  # Load player image
        self.image_ducking = pygame.transform.scale(self.image_ducking, (self.image.get_width() // 1.1, self.image.get_height() // 1.1)) 
        self.image_jumping = pygame.image.load("Files/granny_jump.png").convert_alpha()  # Load player image
        self.image_jumping = pygame.transform.scale(self.image_jumping, (self.image.get_width(), self.image.get_height()))  
        self.rect = self.image.get_rect(topleft=(self.position_x, self.position_y)) # connect image to the rectangle and position it
        self.jump_velocity = 17  # Increase jump velocity for a higher jump
        self.is_jumping = False # we are not instantly jumping
        self.is_ducking = False # we are not instantly ducking
        self.gravity = 0.45  # Gravity for smoother jump descent

    def update_position(self):
        if self.is_jumping:
            self.image = self.image_jumping
            self.rect = self.image.get_rect(topleft=(self.position_x, self.position_y))
            self.position_y -= self.jump_velocity
            self.jump_velocity -= self.gravity  # Gravity affects descent
            if self.position_y >= SCREEN_HEIGHT - 200:
                self.position_y = SCREEN_HEIGHT - 200
                self.is_jumping = False
                self.jump_velocity = 17  # Reset jump velocity after landing

        elif self.is_ducking: # when s is pressed
            self.image = self.image_ducking
            self.rect = self.image.get_rect(midbottom=(self.position_x + 100, SCREEN_HEIGHT - 10)) # SCREEN_HEIGHT-x has to be adjusted, once I know where the floor will be and the flying obstacles
        else: # get back to normal (after having letting go of s)
            self.image = self.image_standing
            self.rect = self.image.get_rect(topleft=(self.position_x, self.position_y))

    def run(self): # the standard mode!
        self.is_jumping = False # du springsch nöd
        self.is_ducking = False # du jumpschs nöd

    def jump(self):
        if not self.is_jumping and not self.is_ducking: # we can't jump and duck simultaneously
            self.is_jumping = True

    def duck(self):
        if not self.is_ducking and not self.is_jumping: # we can't duck and jump simultaneously
            self.is_ducking = True

class Obstacle:
    def __init__(self, image_path, pos_x=SCREEN_WIDTH, pos_y=SCREEN_HEIGHT - 90):
        self.position_x = pos_x
        self.position_y = pos_y
        self.image = pygame.image.load(image_path).convert_alpha()
        self.image = pygame.transform.scale(self.image, (80, 80))
        self.rect = self.image.get_rect(topleft=(self.position_x, self.position_y))

    def update_position(self, game_speed):
        self.position_x -= game_speed
        if self.position_x < -30:
            self.position_x = SCREEN_WIDTH
        self.rect.topleft = (self.position_x, self.position_y)

class MovingObstacle(Obstacle):
    def __init__(self, image_path, pos_x=SCREEN_WIDTH, pos_y=SCREEN_HEIGHT - 170):
        super().__init__(image_path, pos_x, pos_y)
        self.moving = True
        self.velocity = 4.5 #suboptimal aber speed müsste an game speed angepasst werden drum sehr aufwändig

    def move(self):
        self.update_position(self.velocity)

    def update_position(self, velocity):
        self.position_x -= velocity 
        self.rect.topleft = (self.position_x, self.position_y)  

class Cat(MovingObstacle):
    def __init__(self, pos_x=SCREEN_WIDTH):
        super().__init__("Files/cat.png", pos_x)
        self.position_y = SCREEN_HEIGHT - 90  

    def update_position(self, velocity):
        super().update_position(velocity)
        self.position_y = SCREEN_HEIGHT - 90  

class Bat(MovingObstacle):
    def __init__(self):
        super().__init__("Files/bat.png")
        self.position_y = SCREEN_HEIGHT - 270  # do not change, otherwise ducking does not work

    def update_position(self, velocity):
        super().update_position(velocity)
        self.position_y = SCREEN_HEIGHT - 270  

class Table(Obstacle): #pretty straight forward
    def __init__(self):
        self.position_x = SCREEN_WIDTH
        self.position_y = SCREEN_HEIGHT - 90
        self.image = pygame.image.load("Files/table_obstacles.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (100, 100))
        self.rect = self.image.get_rect(topleft=(self.position_x, self.position_y))

# this function is necessary for the starting screen
def start_screen():
    screen.fill(WHITE)

    # Load the grandmother  image
    grandmother_image = pygame.image.load("Files/nana.png")
    aspect_ratio = grandmother_image.get_width() / grandmother_image.get_height()
    new_width = int(130 * aspect_ratio)
    grandmother_image = pygame.transform.scale(grandmother_image, (new_width, 130))

    # Blit (display) the image at the center-top of the screen
    screen.blit(grandmother_image, (SCREEN_WIDTH // 2 - grandmother_image.get_width() // 2, SCREEN_HEIGHT // 4 - 100))

    # Title text
    font_name = pygame.font.match_font("courier")
    title_font = pygame.font.Font(font_name, 55)
    title_text = title_font.render("Nana's Sweet Adventure", True, (221, 160, 221))
    screen.blit(title_text, (SCREEN_WIDTH // 2 - title_text.get_width() // 2, SCREEN_HEIGHT // 4))

    # Instructions
    instructions = [
        "Press 'W' to Jump",
        "Press 'S' to Duck",
        "Avoid obstacles to keep Nana running!",
        "Press SPACE to Start the Game"
    ]

    for i, line in enumerate(instructions):
        text = font.render(line, True, BLACK)
        screen.blit(text, (SCREEN_WIDTH // 2 - text.get_width() // 2, SCREEN_HEIGHT // 2 + i * 40))

    pygame.display.flip()
    # Wait for the player to start the game
    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                waiting = False

def final_screen():
    screen.fill(WHITE)

    # Display congratulatory message
    font = pygame.font.Font(None, 74)
    congrats_text = font.render("Congratulations!", True, (221, 160, 221))
    screen.blit(congrats_text, (SCREEN_WIDTH // 2 - congrats_text.get_width() // 2, SCREEN_HEIGHT // 3))

    subtitle_font = pygame.font.Font(None, 36)
    subtitle_text = subtitle_font.render("You helped Nana reach her cookie!", True, BLACK)
    screen.blit(subtitle_text, (SCREEN_WIDTH // 2 - subtitle_text.get_width() // 2, SCREEN_HEIGHT // 3 + 80))

    retry_text = font.render("Press SPACE to Restart", True, BLACK)
    screen.blit(retry_text, (SCREEN_WIDTH // 2 - retry_text.get_width() // 2, SCREEN_HEIGHT // 2 + 100))

    pygame.display.flip()

    # Wait for the player to restart or quit
    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:  # Restart the game
                    waiting = False  # Exit the final screen

# Game loop
def main():
    clock = pygame.time.Clock()
    game = Game() # game is an object of the Game-class
    start_screen()  # Display the start screen before starting the game
    background_x = 0 # set background position to 0
    game.obstacles = []  
    game.obstacle_timer = 0
    while True:

        background_x -= game.velocity  # Move background left at the same speed as the obstacles
        if background_x <= -SCREEN_WIDTH: #reset when it reaches the end
            background_x = 0

        # Draw two background images side-by-side to create the seamless loop
        screen.blit(background_image, (background_x, 0))
        screen.blit(background_image, (background_x + SCREEN_WIDTH, 0))

        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN: # check if any button is pressed
                if event.key == pygame.K_w: # if a button is pressed, check if it is the w-key
                    game.player.jump() # then let player jump
                if event.key == pygame.K_s: # if the button is s
                    game.player.duck() # let the player duck
            if event.type == pygame.KEYUP: # have you let go of (any) key?
                if event.key == pygame.K_s: # have you let go of key s?
                    game.player.run() # then go back to running
            elif event.type == pygame.MOUSEBUTTONDOWN: # here the restart tracking ocurrs
                if button_rect.collidepoint(event.pos):
                    main()

        # Update game state
        if game.game_active: # when the game is active
            game.update()
            game.display_timer()
            game.display_level_board()

            # Update player position
            game.player.update_position()
            screen.blit(game.player.image, game.player.rect)

            for obstacle in game.obstacles:
                if isinstance(obstacle, MovingObstacle):  # Is it a moving obstacle?
                    obstacle.move()  # use specific move method
                else:
                    obstacle.update_position(game.velocity)  # if not than all normal :)
                screen.blit(obstacle.image, obstacle.rect)

            game.obstacle_timer += 3  # Increment the timer by 1 frame
            if game.obstacle_timer >= game.obstacle_delay:  # Check if enough time has passed
                # Add a new obstacle randomly
                new_obstacle = random.choice([Cat(), Bat(), Table()])
                game.obstacles.append(new_obstacle)  # Add the new obstacle to the game
                game.obstacle_timer = 0

            if game.check_collision():
                game.game_over()
            elif game.level_complete():  # If all levels are completed
                final_screen()  # Display the final screen
                game.start_game()  # Restart the game when done

            # Update level timer
            game.timer -= 1
            if game.timer <= 0:
                game.level += 1
                game.update_game_speed()
                game.timer = 10 * FPS  # Reset the timer for the new level

        else:
            # add a picture of Elmo as End screen and retry button
            img_cookie = pygame.image.load("Files/no_cookies.png").convert()
            img_cookie = pygame.transform.scale(img_cookie, (SCREEN_WIDTH, SCREEN_HEIGHT))
            screen.blit(img_cookie, (0, 0))

            pygame.draw.rect(screen, button_color, button_rect)
            screen.blit(button_text, (text_x, text_y))

        # Refresh screen
        pygame.display.flip()
        clock.tick(FPS)

if __name__ == "__main__":
    main()