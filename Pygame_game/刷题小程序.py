from openpyxl import load_workbook
import sys, pygame

pygame.init()
screen = pygame.display.set_mode((800, 600))

ttf_1 = "fonts/simhei.TTF"

# 字体配置
font_1 = None
font_2 = None
small_font = None
try:
    # 读取本地字体文件，不依赖系统字体库
    font_1 = pygame.font.Font(ttf_1, 35)
    font_2 = pygame.font.Font(ttf_1, 25)
    small_font = pygame.font.Font(ttf_1, 20)
except:
    # 文件不存在再尝试系统字体
    font_list = ["Microsoft YaHei", "SimHei", "SimSun"]
    for name in font_list:
        try:
            font_1 = pygame.font.SysFont(name,35)
            font_2 = pygame.font.SysFont(name, 25)
            small_font = pygame.font.SysFont(name,20)
            break
        except:
            pass
    if not (font_1 and font_2):
        font_1 = pygame.font.Font(None,35)
        font_2 = pygame.font.Font(None, 25)
        small_font = pygame.font.Font(None,20)

# 【关键修改】字体配置：使用跨系统兼容的字体，增加容错
# try:
#     # 优先尝试加载系统常见字体
#     font_1 = pygame.font.SysFont(["SimHei", "Microsoft YaHei", "DejaVu Sans", "Arial"], 35)
#     font_2 = pygame.font.SysFont(["SimHei", "Microsoft YaHei", "DejaVu Sans", "Arial"], 25)
#     font_small = pygame.font.SysFont(["SimHei", "Microsoft YaHei", "DejaVu Sans", "Arial"], 20)
# except:
#     # 容错：加载默认字体
#     font_1 = pygame.font.SysFont(["SimHei", "Microsoft YaHei", "DejaVu Sans", "Arial"], 35)
#     font_2 = pygame.font.Font(None, 25)
#     font_small = pygame.font.Font(None, 20)

white = 255,255,255
black = 0,0,0

# ====================== 换行函数 ======================
def wrap_text(text):
    lines = []
    num = 22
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
# =====================================================

class Trivia(object):
    def __init__(self, filename):
        self.data = []
        self.current = 0
        self.total = 0
        self.correct = 0
        self.answer = ''
        self.wrong_answer = 0
        self.file = filename

    def show_question(self):
        if self.current >= len(self.data):
            return

        q = self.data[self.current]
        # ========== 长题目自动换行显示 ==========
        question_text = f"第{self.current+1}题：{q[0]}"
        lines = wrap_text(question_text)
        y = 60
        for line in lines:
            screen.blit(font_1.render(line, True, white), (50, y))
            y += 40

        # 选项
        answer_text = f"A {q[1]}"
        lines = wrap_text(answer_text)
        y += 20
        for line in lines:
            screen.blit(font_2.render(line, True, white), (100, y))
            y += 30

        answer_text = f"B {q[2]}"
        lines = wrap_text(answer_text)
        y += 20
        for line in lines:
            screen.blit(font_2.render(line, True, white), (100, y))
            y += 30

        answer_text = f"C {q[3]}"
        lines = wrap_text(answer_text)
        y += 20
        for line in lines:
            screen.blit(font_2.render(line, True, white), (100, y))
            y += 30

        answer_text = f"D {q[4]}"
        lines = wrap_text(answer_text)
        y += 20
        for line in lines:
            screen.blit(font_2.render(line, True, white), (100, y))
            y += 40

        self.answer = q[5].strip().upper()

    def next_question(self):
        self.current += 1

    def run_data(self):
        data = load_workbook(self.file)
        sheet = data['Sheet1']
        for row in sheet.iter_rows(values_only=True):
            self.data.append(row)
        self.total = len(self.data)

test = Trivia('test.XLSX')
test.run_data()

state = "question"  # question / answer / end
user_ans = ''
a = True

running = True
while running:
    screen.fill(black)
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False

        if e.type == pygame.KEYDOWN:
            if e.key == pygame.K_ESCAPE:
                running = False
            if state == "question":
                if e.key == pygame.K_a:
                    user_ans = 'A'
                if e.key == pygame.K_b:
                    user_ans = 'B'
                if e.key == pygame.K_c:
                    user_ans = 'C'
                if e.key == pygame.K_d:
                    user_ans = 'D'

                if user_ans:
                    if user_ans == test.answer:
                        test.correct +=1
                    else:
                        test.wrong_answer +=1
                    state = "answer"

            elif state == "answer":
                if e.key == pygame.K_SPACE:
                    test.next_question()
                    if test.current >= test.total:
                        state = "end"
                    else:
                        state = "question"
                    user_ans = ''

            elif state == "end":
                if e.key == pygame.K_SPACE:
                    running = False

    if state == "question":
        test.show_question()

    elif state == "answer":
        test.show_question()
        tip = f"正确答案：{test.answer}   按空格继续"
        screen.blit(font_2.render(tip, True, white), (100, 570))

    elif state == "end":
        screen.blit(font_1.render("答题完毕", True, white), (200,150))
        screen.blit(font_2.render(f"正确：{test.correct}", True, white), (200,250))
        screen.blit(font_2.render(f"错误：{test.wrong_answer}", True, white), (200,320))
        screen.blit(font_2.render("按esc退出", True, white), (200,400))

    pygame.display.flip()

pygame.quit()
sys.exit()

