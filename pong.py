import pygame
import random
from pygame.locals import *

pygame.init()

studio = pygame.display.set_mode((864, 936))
pygame.display.set_caption("Pong")

running = True
clock = pygame.time.Clock()
fps = 60

# --- colours (pure black & white like Atari Pong) ---
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

# --- retro chunky font ---
font_score = pygame.font.SysFont("Cascadia Mono", 100, bold=True)
font_mid   = pygame.font.SysFont("Cascadia Mono", 48,  bold=True)
font_small = pygame.font.SysFont("Cascadia Mono", 28,  bold=True)

W, H = 864, 936

# --- paddle constants ---
PAD_W   = 18
PAD_H   = 110
PAD_SPD = 7

# --- ball ---
BALL_SIZE = 18
BALL_SPD_X = 6
BALL_SPD_Y = 5

score_left  = 0
score_right = 0
WIN_SCORE   = 7

game_over  = False
flying     = False   # game started flag (same pattern as frappibrunch.py)

# ── drawtext (same signature as frappibrunch.py) ─────────────────────────────
def drawtext(text, font, text_col, x, y):
    textobj = font.render(text, True, text_col)
    studio.blit(textobj, (x, y))

# ── Button (same API as frappibrunch.py) ─────────────────────────────────────
class Button:
    def __init__(self, x, y, w, h, text, font):
        self.rect = pygame.Rect(x, y, w, h)
        self.text = text
        self.font = font

    def draw(self):
        action = False
        pos    = pygame.mouse.get_pos()
        hov    = self.rect.collidepoint(pos)
        col    = (80, 80, 80) if hov else (40, 40, 40)
        pygame.draw.rect(studio, col,   self.rect)
        pygame.draw.rect(studio, WHITE, self.rect, 2)
        txt = self.font.render(self.text, True, WHITE)
        studio.blit(txt, (self.rect.centerx - txt.get_width()  // 2,
                          self.rect.centery - txt.get_height() // 2))
        if hov and pygame.mouse.get_pressed()[0]:
            action = True
        return action

# ── Paddle sprite (same sprite pattern as frappibrunch.py Bird/Pipe) ─────────
class Paddle(pygame.sprite.Sprite):
    def __init__(self, x, y, up_key, down_key):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.Surface((PAD_W, PAD_H))
        self.image.fill(WHITE)
        self.rect  = self.image.get_rect()
        self.rect.topleft = (x, y)
        self.up_key   = up_key
        self.down_key = down_key
        self.speed    = 0

    def update(self):
        keys = pygame.key.get_pressed()
        self.speed = 0
        if keys[self.up_key]:
            self.speed = -PAD_SPD
        if keys[self.down_key]:
            self.speed =  PAD_SPD
        self.rect.y += self.speed
        # clamp to screen
        if self.rect.top    < 0:  self.rect.top    = 0
        if self.rect.bottom > H:  self.rect.bottom = H

# ── Ball sprite ───────────────────────────────────────────────────────────────
class Ball(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.Surface((BALL_SIZE, BALL_SIZE))
        self.image.fill(WHITE)
        self.rect  = self.image.get_rect()
        self.reset()

    def reset(self):
        self.rect.center = (W // 2, H // 2)
        # serve toward the side that just lost
        dir_x = random.choice([-1, 1])
        dir_y = random.choice([-1, 1])
        self.vx = BALL_SPD_X * dir_x
        self.vy = BALL_SPD_Y * dir_y

    def update(self, left_paddle, right_paddle):
        if not flying or game_over:
            return

        self.rect.x += self.vx
        self.rect.y += self.vy

        # top / bottom bounce
        if self.rect.top <= 0:
            self.rect.top = 0
            self.vy = abs(self.vy)
        if self.rect.bottom >= H:
            self.rect.bottom = H
            self.vy = -abs(self.vy)

        # paddle collisions
        for pad in [left_paddle, right_paddle]:
            if self.rect.colliderect(pad.rect):
                # push ball out of paddle
                if self.vx < 0:
                    self.rect.left = pad.rect.right
                else:
                    self.rect.right = pad.rect.left
                self.vx = -self.vx
                # slight angle change based on where it hits the paddle
                hit_pos  = (self.rect.centery - pad.rect.top) / PAD_H  # 0..1
                self.vy  = int((hit_pos - 0.5) * 2 * 8)
                if self.vy == 0:
                    self.vy = 1
                # tiny speedup
                if abs(self.vx) < 18:
                    self.vx = int(self.vx * 1.05)

# ── reset / restart (mirrors frappibrunch.py resetgame) ──────────────────────
def resetgame():
    global score_left, score_right, game_over, flying
    score_left  = 0
    score_right = 0
    game_over   = False
    flying      = False
    left_pad.rect.centery  = H // 2
    right_pad.rect.centery = H // 2
    ball.reset()

# ── sprites ───────────────────────────────────────────────────────────────────
left_pad  = Paddle(30,     H // 2 - PAD_H // 2, K_w, K_s)
right_pad = Paddle(W - 30 - PAD_W, H // 2 - PAD_H // 2, K_UP, K_DOWN)
ball      = Ball()

all_sprites   = pygame.sprite.Group(left_pad, right_pad, ball)
paddle_group  = pygame.sprite.Group(left_pad, right_pad)

button_rs    = Button(W // 2 - 130, H // 2 + 60,  260, 56, "Play Again", font_mid)
button_start = Button(W // 2 - 130, H // 2 + 40,  260, 56, "Start",      font_mid)

# ── dashed centre line helper ─────────────────────────────────────────────────
def draw_centre_line():
    dash_h  = 22
    gap     = 16
    x       = W // 2 - 2
    y       = 0
    while y < H:
        pygame.draw.rect(studio, (160, 160, 160),
                         pygame.Rect(x, y, 4, dash_h))
        y += dash_h + gap

# ── main loop ─────────────────────────────────────────────────────────────────
while running:
    clock.tick(fps)

    for event in pygame.event.get():
        if event.type == QUIT:
            running = False
        if event.type == KEYDOWN:
            if not flying and not game_over:
                flying = True   # any key starts the game

    # ── background ──
    studio.fill(BLACK)

    draw_centre_line()

    # ── update ──
    if flying and not game_over:
        left_pad.update()
        right_pad.update()
        ball.update(left_pad, right_pad)

        # scoring
        if ball.rect.right < 0:       # right player scores
            score_right += 1
            if score_right >= WIN_SCORE:
                game_over = True
            else:
                ball.reset()
                pygame.time.delay(600)

        if ball.rect.left > W:        # left player scores
            score_left += 1
            if score_left >= WIN_SCORE:
                game_over = True
            else:
                ball.reset()
                pygame.time.delay(600)

    # ── draw sprites ──
    all_sprites.draw(studio)

    # ── scores (same drawtext call as frappibrunch.py) ──
    # left score sits left-of-centre, right score right-of-centre — classic Pong layout
    left_txt  = font_score.render(str(score_left),  True, WHITE)
    right_txt = font_score.render(str(score_right), True, WHITE)
    studio.blit(left_txt,  (W // 2 - 160 - left_txt.get_width(),  30))
    studio.blit(right_txt, (W // 2 + 160,                         30))

    # ── start screen ──
    if not flying and not game_over:
        drawtext("PONG",              font_score, WHITE, W // 2 - 100, H // 2 - 160)
        drawtext("W/S  vs  ↑/↓",     font_small, (180, 180, 180),
                 W // 2 - 140, H // 2 - 20)
        drawtext(f"First to {WIN_SCORE} wins", font_small, (180, 180, 180),
                 W // 2 - 160, H // 2 + 10)
        if button_start.draw():
            flying = True

    # ── game over screen (mirrors frappibrunch.py game_over block + buttonrs) ──
    if game_over:
        winner = "Left" if score_left >= WIN_SCORE else "Right"
        drawtext(f"{winner} wins!", font_mid,   WHITE,
                 W // 2 - 140, H // 2 - 80)
        drawtext(f"{score_left}  :  {score_right}", font_mid, (200, 200, 200),
                 W // 2 - 110, H // 2 - 20)
        if button_rs.draw():
            resetgame()

    pygame.display.update()

pygame.quit()