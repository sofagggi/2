import pygame
import sys

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pong Pygame")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

PADDLE_WIDTH, PADDLE_HEIGHT = 10, 100
BALL_SIZE = 15
FPS = 60

PADDLE_SPEED = 7
BALL_SPEED_X = 5
BALL_SPEED_Y = 5

font = pygame.font.SysFont("Consolas", 40)

def draw_text(text, font, color, x, y):
    img = font.render(text, True, color)
    screen.blit(img, (x, y))

def main():
    clock = pygame.time.Clock()

  
    paddle_a_rect = pygame.Rect(20, HEIGHT//2 - PADDLE_HEIGHT//2, PADDLE_WIDTH, PADDLE_HEIGHT)
    paddle_b_rect = pygame.Rect(WIDTH - 20 - PADDLE_WIDTH, HEIGHT//2 - PADDLE_HEIGHT//2, PADDLE_WIDTH, PADDLE_HEIGHT)

    ball_rect = pygame.Rect(WIDTH//2 - BALL_SIZE//2, HEIGHT//2 - BALL_SIZE//2, BALL_SIZE, BALL_SIZE)
    ball_dx = BALL_SPEED_X
    ball_dy = BALL_SPEED_Y

    score_a = 0
    score_b = 0

    while True:
 
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        keys = pygame.key.get_pressed()

        if keys[pygame.K_w] and paddle_a_rect.top > 0:
            paddle_a_rect.y -= PADDLE_SPEED
        if keys[pygame.K_s] and paddle_a_rect.bottom < HEIGHT:
            paddle_a_rect.y += PADDLE_SPEED

        if keys[pygame.K_UP] and paddle_b_rect.top > 0:
            paddle_b_rect.y -= PADDLE_SPEED
        if keys[pygame.K_DOWN] and paddle_b_rect.bottom < HEIGHT:
            paddle_b_rect.y += PADDLE_SPEED

        ball_rect.x += ball_dx
        ball_rect.y += ball_dy

        if ball_rect.top <= 0 or ball_rect.bottom >= HEIGHT:
            ball_dy *= -1

        if ball_rect.colliderect(paddle_a_rect) or ball_rect.colliderect(paddle_b_rect):
            ball_dx *= -1

        if ball_rect.left <= 0:
            score_b += 1
            ball_rect.center = (WIDTH//2, HEIGHT//2)
            ball_dx *= -1
        
        if ball_rect.right >= WIDTH:
            score_a += 1
            ball_rect.center = (WIDTH//2, HEIGHT//2)
            ball_dx *= -1

        screen.fill(BLACK)
        

        pygame.draw.rect(screen, WHITE, paddle_a_rect)
        pygame.draw.rect(screen, WHITE, paddle_b_rect)
        pygame.draw.ellipse(screen, WHITE, ball_rect)
        pygame.draw.aaline(screen, WHITE, (WIDTH//2, 0), (WIDTH//2, HEIGHT))

        draw_text(str(score_a), font, WHITE, WIDTH//4, 20)
        draw_text(str(score_b), font, WHITE, WIDTH * 3//4, 20)

        pygame.display.flip()
        clock.tick(FPS)

if __name__ == "__main__":
    main()