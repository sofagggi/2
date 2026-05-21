import pygame
import sys

pygame.init()

TILE_SIZE = 30
WIDTH, HEIGHT = 19 * TILE_SIZE, 11 * TILE_SIZE
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pac-Man Lite")

BLACK = (0, 0, 0)
YELLOW = (255, 255, 0)
BLUE = (0, 0, 255)
WHITE = (255, 255, 255)

LEVEL = [
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
    [1,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,1],
    [1,0,1,1,0,1,1,1,0,1,0,1,1,1,0,1,1,0,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,0,1,1,0,1,0,1,1,1,1,1,0,1,0,1,1,0,1],
    [1,0,0,0,0,1,0,0,0,1,0,0,0,1,0,0,0,0,1],
    [1,0,1,1,0,1,1,1,0,1,0,1,1,1,0,1,1,0,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,0,1,1,0,1,1,1,0,1,0,1,1,1,0,1,1,0,1],
    [1,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,1],
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
]

class Pacman:
    def __init__(self, x, y):
        self.x = x 
        self.y = y
        self.dir = (0, 0)
        self.next_dir = (0, 0)

    def move(self):
        new_x = self.x + self.next_dir[0]
        new_y = self.y + self.next_dir[1]
        
        if LEVEL[new_y][new_x] != 1:
            self.dir = self.next_dir

        new_x = self.x + self.dir[0]
        new_y = self.y + self.dir[1]

        if LEVEL[new_y][new_x] != 1:
            self.x = new_x
            self.y = new_y

    def draw(self):
        center = (self.x * TILE_SIZE + TILE_SIZE // 2, 
                  self.y * TILE_SIZE + TILE_SIZE // 2)
        pygame.draw.circle(screen, YELLOW, center, TILE_SIZE // 2 - 2)

def main():
    clock = pygame.time.Clock()
    pacman = Pacman(1, 1)
    score = 0

    while True:
        screen.fill(BLACK)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:    pacman.next_dir = (0, -1)
                if event.key == pygame.K_DOWN:  pacman.next_dir = (0, 1)
                if event.key == pygame.K_LEFT:  pacman.next_dir = (-1, 0)
                if event.key == pygame.K_RIGHT: pacman.next_dir = (1, 0)

        
        pacman.move()

        if LEVEL[pacman.y][pacman.x] == 0:
            LEVEL[pacman.y][pacman.x] = 2 
            score += 10

        for row_idx, row in enumerate(LEVEL):
            for col_idx, tile in enumerate(row):
                rect = pygame.Rect(col_idx * TILE_SIZE, row_idx * TILE_SIZE, TILE_SIZE, TILE_SIZE)
                if tile == 1:
                    pygame.draw.rect(screen, BLUE, rect)
                elif tile == 0:
                    pygame.draw.circle(screen, WHITE, rect.center, 3)

        pacman.draw()

        font = pygame.font.SysFont("Arial", 24)
        score_text = font.render(f"Score: {score}", True, WHITE)
        screen.blit(score_text, (10, HEIGHT - 35))

        pygame.display.flip()
        clock.tick(10)

if __name__ == "__main__":
    main()