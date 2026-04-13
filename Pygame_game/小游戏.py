import pygame
import random
import sys

# 初始化Pygame
pygame.init()

# 游戏窗口配置
WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.SCALED)
pygame.display.set_caption("飞行棋小游戏")

# 颜色定义
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
BLACK = (0, 0, 0)

# ====================== 网格参数计算 ======================
GRID_COLS = 8  # 8列
GRID_ROWS = 6  # 6行
CELL_WIDTH = WIDTH // GRID_COLS  # 每个格子宽度 = 800/8 = 100
CELL_HEIGHT = HEIGHT // GRID_ROWS  # 每个格子高度 = 600/6 = 100

# 字体配置
try:
    font = pygame.font.SysFont(["SimHei", "Microsoft YaHei", "DejaVu Sans", "Arial"], 45)
    small_font = pygame.font.SysFont(["SimHei", "Microsoft YaHei", "DejaVu Sans", "Arial"], 30)
except:
    font = pygame.font.Font(None, 45)
    small_font = pygame.font.Font(None, 30)

"""==================== 棋盘绘制 ===================="""
def draw_board():
    # 垂直线（分隔列）
    for col in range(1, GRID_COLS):
        if col == 1 or col == 7:
            x_line = col * CELL_WIDTH
            pygame.draw.line(screen, BLACK, (x_line, 0), (x_line, HEIGHT), 1)
        else:
            x_line = col * CELL_WIDTH
            pygame.draw.line(screen, BLACK, (x_line, 0), (x_line, 100), 1)
            pygame.draw.line(screen, BLACK, (x_line, 500), (x_line, 600), 1)

    # 水平线（分隔行）
    for row in range(1, GRID_ROWS):
        if row == 1 or row == 5:
            y_line = row * CELL_HEIGHT
            pygame.draw.line(screen, BLACK, (0, y_line), (WIDTH, y_line), 1)
        else:
            y_line = row * CELL_HEIGHT
            pygame.draw.line(screen, BLACK, (0, y_line), (100, y_line), 1)
            pygame.draw.line(screen, BLACK, (700, y_line), (800, y_line), 1)

"""==================== 图片安全加载 ===================="""
def load_image_safe(path, size=None):
    try:
        img = pygame.image.load(path).convert_alpha()
        if size:
            img = pygame.transform.smoothscale(img, size)
        return img
    except:
        surf = pygame.Surface(size if size else (50, 50))
        surf.fill(WHITE)
        return surf

# 加载图片
dice_images = [load_image_safe(f'{i+1}.jpg', (80, 80)) for i in range(6)]
dice_rect = dice_images[0].get_rect(center=(400, 450))

# 格子文字
text = [
    '开始/结束', '1', '2', '3', '4', '5', '6', '7', '8', '9',
    '10', '11', '12', '13', '14', '15', '16', '17',
    '18', '19', '20', '21', '22', '23'
]

"""==================== 工具函数 ===================="""
def dice():
    return random.randint(1, 6)

def show_dice(num):
    screen.blit(dice_images[num-1], dice_rect)

def grid_to_pos_r(x, y):
    return int(40 + y * 100), int(40 + x * 100)

def grid_to_pos_b(x, y):
    return int(60 + y * 100), int(60 + x * 100)

"""==================== 棋子核心类 ===================="""
class Chess:
    def __init__(self):
        self.place_r = [0, 0]
        self.place_b = [0, 0]
        self.red_turn = True    # 红方先手

    def get_grid_text(self, x, y):
        # 计算当前格子编号（修复版）
        if x == 0:
            idx = y
        elif y == 7:
            idx = 7 + x
        elif x == 5 or y == 0:
            idx = 23 - (x+y) +1
        else:
            idx = 0
        return text[min(idx, 23)]

    def move(self, dice_num):
        # 获取当前要移动的棋子
        if self.red_turn:
            x, y = self.place_r
        else:
            x, y = self.place_b

        #移动步数
        for i in range(dice_num):
            if x == 0:
                if y != 7:
                    y += 1
                else:
                    x += 1
            elif x == 5:
                if y != 0:
                    y -= 1
                else:
                    x -= 1
                    if x == 0:
                        if self.red_turn:
                            self.place_r = [x, y]
                        else:
                            self.place_b = [x, y]
                        return 'result'
            else:
                if y == 7:
                    x += 1
                elif y == 0:
                    x -= 1
                    if x == 0:
                        if self.red_turn:
                            self.place_r = [x, y]
                        else:
                            self.place_b = [x, y]
                        return 'result'
        if self.red_turn:
            self.place_r = [x, y]
        else:
            self.place_b = [x, y]
        return 'run'

#==================== 初始化 ====================
chess = Chess()
running = True
clock = pygame.time.Clock()
game_state = "throw"
current_dice = 1

#==================== 主循环 ====================
while running:
    # 填充背景
    screen.fill(WHITE)

    # 绘制棋盘
    draw_board()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if game_state == "throw":
                if event.key == pygame.K_SPACE:
                    # 掷骰子
                    current_dice = dice()
                    game_state = chess.move(current_dice)

            elif game_state == "result":
                if event.key == pygame.K_ESCAPE:
                    running = False

    # 绘制棋子
    rx, ry = grid_to_pos_r(*chess.place_r)
    bx, by = grid_to_pos_b(*chess.place_b)
    rect_red = (rx, ry)
    rect_blue = (bx, by)
    pygame.draw.circle(screen, RED, rect_red,20, 0)
    pygame.draw.circle(screen, BLUE, rect_blue, 20, 0)

    # 显示骰子
    show_dice(current_dice)

    # ========== 【格子文字显示修复】 ==========
    if chess.red_turn:
        txt = chess.get_grid_text(*chess.place_r)
        color = RED
    else:
        txt = chess.get_grid_text(*chess.place_b)
        color = BLUE

    tip_text = font.render(f"当前格子：{txt}", True, color)
    screen.blit(tip_text, (150, 250))

    # 状态提示
    if game_state == "throw":
        turn = "红方" if chess.red_turn else "蓝方"
        color = RED if chess.red_turn else BLUE
        tip = font.render(f"{turn}回合 → 按空格掷骰子", True, color)
        screen.blit(tip, (150, 150))

    elif game_state == "run":
        if chess.red_turn:
            chess.red_turn = False
        else:
            chess.red_turn = True

        game_state = "throw"

    elif game_state == "result":
        win = "红方获胜！" if chess.red_turn else "蓝方获胜！"
        screen.blit(font.render(win, True, color), (250, 200))
        screen.blit(small_font.render("按ESC退出", True, BLACK), (300, 320))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()