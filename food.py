import random
import pygame


class Food:
    """Uma classe para gerir a comida."""

    def __init__(self, game):
        """Inicializar a comida e carregar a imagem."""
        self.screen = game.screen
        self.settings = game.settings
        size = self.settings.cell_size

        try:
            img = pygame.image.load(self.settings.food_img).convert_alpha()
            self.image = pygame.transform.smoothscale(img, (size, size))
        except (pygame.error, FileNotFoundError):
            # Se a imagem não existir, usa um círculo vermelho simples
            print(f"Aviso: não foi possível carregar {self.settings.food_img}")
            self.image = pygame.Surface((size, size), pygame.SRCALPHA)
            pygame.draw.circle(
                self.image, self.settings.food_color,
                (size // 2, size // 2), int(size * 0.3),
            )

        self.rect = self.image.get_rect()
        self.respawn([])

    def respawn(self, occupied_rects):
        """Colocar a comida centrada numa célula livre da grelha."""
        s = self.settings
        size = s.cell_size
        all_cells = [
            (col, row)
            for col in range(s.cols)
            for row in range(s.rows)
        ]
        random.shuffle(all_cells)

        for col, row in all_cells:
            cell_rect = pygame.Rect(
                s.board_x + col * size, s.board_y + row * size, size, size
            )
            candidate = self.image.get_rect(center=cell_rect.center)
            if not any(candidate.colliderect(r) for r in occupied_rects):
                self.rect = candidate
                break

    def blitme(self):
        """Desenhar a comida centrada na célula."""
        self.screen.blit(self.image, self.rect)
