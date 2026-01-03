"""
Minimal bouncing ball demo using Pygame.
- Window: 800x600
- Ball bounces off window edges
- Space to pause, ESC to quit
"""
import sys
import pygame

WIDTH, HEIGHT = 800, 600
BALL_RADIUS = 20
FPS = 60

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Bouncing Ball")
    clock = pygame.time.Clock()

    ball_pos = [WIDTH // 2, HEIGHT // 2]
    ball_vel = [4, 3]
    ball_color = (255, 160, 160)
    bg_color = (30, 30, 30)

    paused = False

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
                elif event.key == pygame.K_SPACE:
                    paused = not paused

        if not paused:
            # update physics
            ball_pos[0] += ball_vel[0]
            ball_pos[1] += ball_vel[1]

            # collision with left/right
            if ball_pos[0] - BALL_RADIUS <= 0:
                ball_pos[0] = BALL_RADIUS
                ball_vel[0] = -ball_vel[0]
            elif ball_pos[0] + BALL_RADIUS >= WIDTH:
                ball_pos[0] = WIDTH - BALL_RADIUS
                ball_vel[0] = -ball_vel[0]

            # collision with top/bottom
            if ball_pos[1] - BALL_RADIUS <= 0:
                ball_pos[1] = BALL_RADIUS
                ball_vel[1] = -ball_vel[1]
            elif ball_pos[1] + BALL_RADIUS >= HEIGHT:
                ball_pos[1] = HEIGHT - BALL_RADIUS
                ball_vel[1] = -ball_vel[1]

        # render
        screen.fill(bg_color)
        pygame.draw.circle(screen, ball_color, (int(ball_pos[0]), int(ball_pos[1])), BALL_RADIUS)

        # HUD
        font = pygame.font.SysFont(None, 20)
        status = "Paused" if paused else "Running"
        txt = font.render(f"{status} - Space: pause, Esc: quit", True, (200,200,200))
        screen.blit(txt, (8, 8))

        pygame.display.flip()
        clock.tick(FPS)

if __name__ == "__main__":
    main()
