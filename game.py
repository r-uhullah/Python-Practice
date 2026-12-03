import pygame

pygame.init()
screen = pygame.display.set_mode((720, 480))
clock = pygame.time.Clock()
running = True
dt = 0
score = 0

game_over = False

player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)
enemy_pos = pygame.Vector2(15, 15)
font = pygame.font.SysFont("arial", 36)


player_img = pygame.image.load("player.png").convert_alpha()
player_img = pygame.transform.scale(player_img, (40, 40))  # Width, Height in pixels

enemy_img = pygame.image.load("enemy.png").convert_alpha()
enemy_img = pygame.transform.scale(enemy_img, (30, 30))


while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill("black")

    if not game_over:
        score += dt

    score_surface = font.render(f"Score: {score:.1f}", True, "white")
    score_rect = score_surface.get_rect(center=(620, 20))
    screen.blit(score_surface, score_rect)

    pygame.draw.circle(screen, "purple", player_pos, 20)
    pygame.draw.circle(screen, "red", enemy_pos, 15)

    player_pos.x = max(20, min(screen.get_width() - 20, player_pos.x))
    player_pos.y = max(20, min(screen.get_height() - 20, player_pos.y))

    if not game_over:
        direction = player_pos - enemy_pos
        if direction.length() > 0:
            direction = direction.normalize()
        enemy_pos += direction * 250 * dt

    if player_pos.distance_to(enemy_pos) < 35:
        text_surface = font.render("Game Over!", True, "white")
        text_rect = text_surface.get_rect(
            center=(screen.get_width() / 2, screen.get_height() / 2)
        )
        screen.blit(text_surface, text_rect)
        game_over = True

    keys = pygame.key.get_pressed()
    if not game_over:
        move = pygame.Vector2(
            keys[pygame.K_d] - keys[pygame.K_a], keys[pygame.K_s] - keys[pygame.K_w]
        )
        if move.length() > 0:
            player_pos += move.normalize() * 300 * dt

    if keys[pygame.K_r]:
        game_over = False
        player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)
        enemy_pos = pygame.Vector2(15, 15)
        score = 0
    if keys[pygame.K_l]:
        running = False

    pygame.display.flip()
    dt = clock.tick(60) / 1000

pygame.quit()
