import pygame
import random
import sys
import os
from tkinter import messagebox
import tkinter

text_r = []
text_b = []
final = []

#文件加载
def persistent_path(relative_path):
    # 1. 单文件打包模式：有_MEIPASS，资源在临时解压根目录
    if hasattr(sys, "_MEIPASS"):
        base_path = sys._MEIPASS
    else:
        # 2. 文件夹打包模式：exe在dist/小游戏，资源在同目录下 _internal
        exe_dir = os.path.dirname(os.path.abspath(sys.executable))
        internal_dir = os.path.join(exe_dir, "_internal")
        if os.path.exists(internal_dir):
            base_path = internal_dir
        else:
            # 本地开发运行
            base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

#创建一个获取文档的GUI界面
class Gdata:
    def __init__(self, root):
        self.root = root
        self.root.title('获取信息')
        self.root.geometry('480x200')
        self.create_widgets()

    def create_widgets(self):
        # 提示标签
        label = tkinter.Label(self.root, text='输入文件：')
        label.place(x=20, y=30, width=100, height=30)

        # 输入框
        self.entry = tkinter.Entry(self.root)
        self.entry.place(x=125, y=30, width=260, height=30)

        # 清空按钮
        button_movie_link = tkinter.Button(self.root, text='清空', command=self.empty)
        button_movie_link.place(x=400, y=30, width=50, height=30)

        #开始按钮
        button_movie = tkinter.Button(self.root, text='开始', command=self.r_data)
        button_movie.place(x=240, y=80, width=125, height=40)

    def empty(self):
        self.entry.delete(0, 'end')

    def r_data(self):
        f = self.entry.get()
        n_l = 0
        with open(f, 'r', encoding='utf-8') as f1:
            for data in f1:
                d_l = data.split(';')
                if len(d_l)==2:
                    text_r.append(d_l[0])
                    text_b.append(d_l[1])
                    n_l += 1
                else:
                    final.append(data)
        if n_l == 24 or n_l == 28 or n_l == 32:
            self.root.destroy()
        else:
            messagebox.showerror("错误", f'错误文件信息')


root = tkinter.Tk()
gdata = Gdata(root)
root.mainloop()

"""模式：24、28、32"""

n = len(text_r)
w = (n + 8)//4

# 初始化Pygame
pygame.init()

# 游戏窗口配置
WIDTH = w*100
HEIGHT = (w-2)*100
screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.SCALED)
pygame.display.set_caption("小游戏")

# 颜色定义
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
BLACK = (0, 0, 0)

# ====================== 网格参数计算 ======================
GRID_COLS = w  # 8列
GRID_ROWS = w-2  # 6行
CELL_WIDTH = WIDTH // GRID_COLS  # 每个格子宽度 = 800/8 = 100
CELL_HEIGHT = HEIGHT // GRID_ROWS  # 每个格子高度 = 600/6 = 100

ttf_1 = persistent_path("fonts/simhei.TTF")

# 字体配置
font = None
small_font = None
try:
    # 读取本地字体文件，不依赖系统字体库
    font = pygame.font.Font(ttf_1, 40)
    small_font = pygame.font.Font(ttf_1, 25)
except:
    # 文件不存在再尝试系统字体
    font_list = ["Microsoft YaHei", "SimHei", "SimSun"]
    for name in font_list:
        try:
            font = pygame.font.SysFont(name,40)
            small_font = pygame.font.SysFont(name,25)
            break
        except:
            pass
    if not font:
        font = pygame.font.Font(None,45)
        small_font = pygame.font.Font(None,30)

"""==================== 棋盘绘制 ===================="""
def draw_board():
    # 垂直线（分隔列）
    for col in range(1, GRID_COLS):
        if col == 1 or col == w-1:
            x_line = col * CELL_WIDTH
            pygame.draw.line(screen, BLACK, (x_line, 0), (x_line, HEIGHT), 1)
        else:
            x_line = col * CELL_WIDTH
            pygame.draw.line(screen, BLACK, (x_line, 0), (x_line, 100), 1)
            pygame.draw.line(screen, BLACK, (x_line, HEIGHT-100), (x_line, HEIGHT), 1)

    # 水平线（分隔行）
    for row in range(1, GRID_ROWS):
        if row == 1 or row == w-3:
            y_line = row * CELL_HEIGHT
            pygame.draw.line(screen, BLACK, (0, y_line), (WIDTH, y_line), 1)
        else:
            y_line = row * CELL_HEIGHT
            pygame.draw.line(screen, BLACK, (0, y_line), (100, y_line), 1)
            pygame.draw.line(screen, BLACK, (WIDTH-100, y_line), (WIDTH, y_line), 1)

"""==================== 图片安全加载 ===================="""
def load_image_safe(name_, size=None):
    try:
        path = persistent_path(name_)
        img = pygame.image.load(path).convert_alpha()
        if size:
            img = pygame.transform.smoothscale(img, size)
        return img
    except:
        surf = pygame.Surface(size if size else (50, 50))
        surf.fill(WHITE)
        return surf

# 加载图片
dice_images = [load_image_safe(f'images/{i+1}.jpg', (80, 80)) for i in range(6)]
dice_rect = dice_images[0].get_rect(center=(WIDTH//2, HEIGHT-150))

# 格子文字
# text_r = [
#     '脱光衣服', '戴上项圈', '带上尾巴', '带上眼罩', '带上口塞', '请求全程录像', '亲吻对方全身', '请求对方进行捆绑', '和对方拥抱1min', '和对方对视1min',
#     '亲吻对方2min','舌吻对方2min', '将对方手放在自己胸上2min', '将对方的手放在自己私部3min', '在对方面前自慰1min', '含住对方乳头3min',
#     '将对方手指含在口中3min','将对方手指插入自己阴道，并抽查5次', '给对方口2min', '请求对方带上假阳具，并插入阴道，抽插3次',
#     '请求对方带上假阳具，并插入肛门，抽插3次','请求对方带上假阳具，从后方插入阴道，并抽插5次',
#     '请求对方带上假阳具，从后方插入肛门，并抽插5次', '请求对方让自己高潮一次'
# ]
#
# text_b = [
#     '开始/结束', '1', '2', '3', '4', '5', '6', '7', '8', '9',
#     '10', '11', '12', '13', '14', '15', '16', '17',
#     '18', '19', '20', '21', '22', '23'
# ]


"""==================== 工具函数 ===================="""
def dice():
    if n == 24:
        return random.randint(1, 2)
    elif n == 28:
        return random.randint(1, 4)
    else:
        return random.randint(1, 6)

def show_dice(num):
    screen.blit(dice_images[num-1], dice_rect)

def grid_to_pos_r(x, y):
    return int(40 + y * 100), int(40 + x * 100)

def grid_to_pos_b(x, y):
    return int(60 + y * 100), int(60 + x * 100)

# ====================== 换行函数 ======================
def wrap_text(text, n_a):
    lines = []
    if n_a == 24:
        num = 13
    else:
        num = 18
    n = len(text)//num
    m = len(text)%num
    if n >= 1 and m == 0:
        for i in range(0,n+1):
            word = text[num*i:num*(i+1)]
            lines.append(word)
    elif n >= 1 and m != 0:
        for i in range(0,n):
            word = text[num * i:num * (i + 1)]
            lines.append(word)
        word = text[num*n:]
        lines.append(word)
    else:
        word = text[0:]
        lines.append(word)
    return lines

"""==================== 棋子核心类 ===================="""
class Chess:
    def __init__(self):
        self.place_r = [0, 0]
        self.place_b = [0, 0]
        self.red_turn = True    # 红方先手

    def get_text(self, x, y):
        # 计算当前格子编号（修复版）
        if x == 0:
            idx = y
        elif y == GRID_COLS-1:
            idx = GRID_COLS-1 + x
        elif x == GRID_ROWS-1 or y == 0:
            idx = n - (x+y)
        else:
            idx = 0
        if self.red_turn:
            return text_r[min(idx, n-1)]
        else:
            return text_b[min(idx, n-1)]

    def move(self, dice_num):
        # 获取当前要移动的棋子
        if self.red_turn:
            x, y = self.place_r
        else:
            x, y = self.place_b

        #移动步数
        for i in range(dice_num):
            if x == 0:
                if y != GRID_COLS-1:
                    y += 1
                else:
                    x += 1
            elif x == GRID_ROWS-1:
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
                if y == GRID_COLS-1:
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

# ==================== 初始化 ====================
chess = Chess()
running = True
clock = pygame.time.Clock()
game_state = "throw"
current_dice = 1

# ==================== 主循环 ====================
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
    pygame.draw.circle(screen, RED, rect_red, 20, 0)
    pygame.draw.circle(screen, BLUE, rect_blue, 20, 0)

    # 显示骰子
    show_dice(current_dice)

    # 状态提示
    if game_state == "throw":
        # ========== 【格子文字显示修复】 ==========
        if chess.red_turn:
            txt = chess.get_text(*chess.place_r)
            color = RED
        else:
            txt = chess.get_text(*chess.place_b)
            color = BLUE

        tip_text = small_font.render(f"任务：", True, color)
        screen.blit(tip_text, (WIDTH-650, HEIGHT-400))

        lines_0 = wrap_text(txt, n)
        y_l = HEIGHT-350
        for line in lines_0:
            screen.blit(font.render(line, True, color), (WIDTH-650, y_l))
            y_l += 40

        turn = "红方" if chess.red_turn else "蓝方"
        color = RED if chess.red_turn else BLUE
        tip = font.render(f"{turn}完成后 → 按空格掷骰子", True, color)
        screen.blit(tip, (WIDTH-650, HEIGHT-455))

    elif game_state == "run":
        if chess.red_turn:
            chess.red_turn = False
        else:
            chess.red_turn = True

        game_state = "throw"

    elif game_state == "result":
        win = "红方获胜！" if chess.red_turn else "蓝方获胜！"
        color = RED if chess.red_turn else BLUE
        screen.blit(font.render(f"{win}", True, color), (WIDTH-600, HEIGHT-400))
        screen.blit(font.render(final[0], True, color), (WIDTH-600, HEIGHT-350))
        screen.blit(small_font.render("按ESC退出", True, BLACK), (WIDTH//2-50, HEIGHT-230))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()

