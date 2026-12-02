import sys
import pygame
from settings import Settings
from snake import Snake
from food import Food


class SnakeGame:
    """Classe principal para gerir o jogo Snake."""

    def __init__(self):
        """Inicializar o jogo e criar os recursos."""
        pygame.init()
        self.settings = Settings()

        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height)
        )
        pygame.display.set_caption("Snake Game")

        self.background = self._build_background()

        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont(None, 36)
        self.game_over_font = pygame.font.SysFont(None, 64)

        self.snake = Snake(self)
        self.food = Food(self)
        self.food.respawn(self.snake.segments)

        self.score = 0
        self.game_over = False
        self.last_step = pygame.time.get_ticks()

    def _build_background(self):
        """Desenhar o fundo por código: moldura, tabuleiro 12x6 e painel da pontuação."""
        st = self.settings
        bg = pygame.Surface((st.screen_width, st.screen_height))

        # Moldura com gradiente vertical
        top, bottom = st.frame_color_top, st.frame_color_bottom
        for y in range(st.screen_height):
            t = y / (st.screen_height - 1)
            color = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
            pygame.draw.line(bg, color, (0, y), (st.screen_width, y))

        board_rect = pygame.Rect(
            st.board_x, st.board_y, st.board_width, st.board_height
        )

        # Sombra suave atrás do tabuleiro
        shadow_rect = board_rect.inflate(24, 24)
        shadow = pygame.Surface(shadow_rect.size, pygame.SRCALPHA)
        pygame.draw.rect(shadow, (0, 0, 0, 90), shadow.get_rect(), border_radius=18)
        bg.blit(shadow, (shadow_rect.x + 4, shadow_rect.y + 8))

        # Borda do tabuleiro
        pygame.draw.rect(
            bg, st.board_border_color, board_rect.inflate(16, 16), border_radius=12
        )

        # Células em xadrez, alinhadas com a grelha da cobra e da comida
        size = st.cell_size
        for col in range(st.cols):
            for row in range(st.rows):
                color = (
                    st.cell_color_light if (col + row) % 2 == 0 else st.cell_color_dark
                )
                pygame.draw.rect(
                    bg,
                    color,
                    (st.board_x + col * size, st.board_y + row * size, size, size),
                )

        # Painel da pontuação (o texto é desenhado por cima em _update_screen)
        panel = pygame.Rect(st.board_x - 12, 26, 240, 44)
        pygame.draw.rect(bg, st.panel_color, panel, border_radius=10)

        # Título à direita
        title_font = pygame.font.SysFont(None, 56)
        title = title_font.render("SNAKE", True, st.title_color)
        title_rect = title.get_rect(
            midright=(st.board_x + st.board_width, panel.centery)
        )
        bg.blit(title, title_rect)

        return bg

    def run_game(self):
        """Iniciar o ciclo principal do jogo."""
        step_ms = 1000 / self.settings.fps
        while True:
            self._check_events()
            now = pygame.time.get_ticks()
            if not self.game_over and now - self.last_step >= step_ms:
                self.last_step += step_ms
                # Evita acumular passos se o jogo ficar parado (ex.: janela arrastada)
                if now - self.last_step > step_ms:
                    self.last_step = now
                self._update_game()

            progress = 1.0 if self.game_over else (now - self.last_step) / step_ms
            self._update_screen(progress)
            self.clock.tick(self.settings.render_fps)

    def _check_events(self):
        """Responder a eventos do teclado e da janela."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)

    def _check_keydown_events(self, event):
        """Responder a pressionamentos de teclas."""
        if event.key == pygame.K_q:
            sys.exit()
        elif event.key in (pygame.K_UP, pygame.K_w):
            self.snake.change_direction((0, -1))
        elif event.key in (pygame.K_DOWN, pygame.K_s):
            self.snake.change_direction((0, 1))
        elif event.key in (pygame.K_LEFT, pygame.K_a):
            self.snake.change_direction((-1, 0))
        elif event.key in (pygame.K_RIGHT, pygame.K_d):
            self.snake.change_direction((1, 0))
        elif event.key == pygame.K_r and self.game_over:
            self._restart_game()

    def _update_game(self):
        """Atualizar o estado da cobra e verificar colisão com a comida."""
        if not self.snake.update():
            self.game_over = True
            return

        if self.snake.segments[0].colliderect(self.food.rect):
            self.snake.grow()
            self.score += 1
            self.food.respawn(self.snake.segments)

    def _restart_game(self):
        """Reiniciar o jogo."""
        self.score = 0
        self.game_over = False
        self.snake.reset()
        self.food.respawn(self.snake.segments)
        self.last_step = pygame.time.get_ticks()

    def _update_screen(self, progress=1.0):
        """Atualizar as imagens no ecrã."""
        self.screen.blit(self.background, (0, 0))
        self.food.blitme()
        self.snake.blitme(progress)

        score_surf = self.font.render(f"Pontos: {self.score}", True, self.settings.text_color)
        self.screen.blit(score_surf, (self.settings.board_x, 35))

        if self.game_over:
            over_surf = self.game_over_font.render("GAME OVER", True, (255, 80, 80))
            restart_surf = self.font.render(
                "Pressiona R para recomeçar ou Q para sair", True, self.settings.text_color
            )
            over_rect = over_surf.get_rect(
                center=(self.settings.screen_width // 2, self.settings.screen_height // 2 - 25)
            )
            restart_rect = restart_surf.get_rect(
                center=(self.settings.screen_width // 2, self.settings.screen_height // 2 + 25)
            )
            self.screen.blit(over_surf, over_rect)
            self.screen.blit(restart_surf, restart_rect)

        pygame.display.flip()


if __name__ == "__main__":
    game = SnakeGame()
    game.run_game()
