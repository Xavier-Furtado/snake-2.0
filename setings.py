import os


class Settings:
    """Uma classe para armazenar as configurações do jogo Snake."""

    def __init__(self):
        """Inicializar as configurações do jogo."""
        self.screen_width = 1600
        self.screen_height = 900

        # Grelha de 12x6 células de 125 px (igual aos quadrados do tabuleiro.png)
        self.cell_size = 125
        self.cols = 12
        self.rows = 6

        # Posição do tabuleiro no ecrã (centrado na horizontal, espaço em cima para a pontuação)
        self.board_width = self.cols * self.cell_size    # 1500
        self.board_height = self.rows * self.cell_size   # 750
        self.board_x = (self.screen_width - self.board_width) // 2
        self.board_y = 100

        # Velocidade: passos da cobra por segundo e taxa de desenho do ecrã
        self.fps = 10
        self.render_fps = 60
        self.text_color = (255, 255, 255)

        # Imagem da maçã (caminho relativo à pasta deste ficheiro)
        base = os.path.dirname(os.path.abspath(__file__))
        self.food_img = os.path.join(base, "images", "food.png")

        # Cores do fundo (desenhado por código)
        self.frame_color_top = (22, 52, 30)
        self.frame_color_bottom = (10, 30, 18)
        self.board_border_color = (14, 38, 22)
        self.cell_color_light = (170, 215, 81)
        self.cell_color_dark = (162, 209, 73)
        self.panel_color = (30, 70, 42)
        self.title_color = (170, 215, 81)

        # Cores da cobra e da comida (desenhadas por código)
        self.snake_color = (52, 120, 246)
        self.food_color = (226, 52, 52)
        self.food_highlight_color = (255, 170, 170)
