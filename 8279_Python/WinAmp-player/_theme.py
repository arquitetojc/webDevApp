"""Colors, sizes and layout rectangles for the Winamp-style player."""
import pygame

WIDTH, HEIGHT = 550, 265
FPS = 30

# Classic Winamp-inspired dark gunmetal & neon green/gold palette
BG_OUTER = (55, 57, 66)
PANEL_DARK = (34, 35, 42)
SCREEN_BG = (14, 18, 16)
BEVEL_LIGHT = (130, 134, 148)
BEVEL_DARK = (22, 23, 28)
BTN_FACE = (82, 85, 98)
BTN_ACTIVE = (105, 110, 128)
GREEN_BRIGHT = (57, 255, 110)
GREEN_DIM = (22, 75, 38)
GOLD_BAR = (238, 198, 62)
ORANGE_SLIDER = (235, 145, 25)
TEXT_GRAY = (175, 180, 192)
WHITE = (240, 242, 248)
RED = (255, 80, 70)

# Visualizer
NUM_BARS = 20

# Layout rectangles
WIN_RECT = pygame.Rect(14, 14, WIDTH - 28, HEIGHT - 28)
TITLE_BAR = pygame.Rect(22, 22, WIDTH - 44, 24)
SPEC_RECT = pygame.Rect(28, 58, 150, 88)
SONG_BOX = pygame.Rect(242, 58, 278, 28)
VOL_TRACK_RECT = pygame.Rect(272, 127, 130, 8)
PROG_RECT = pygame.Rect(28, 162, WIDTH - 56, 12)
SHUFFLE_RECT = pygame.Rect(400, 192, 118, 34)

# Transport buttons: Prev, Play, Pause, Stop, Next
TRANSPORT_LABELS = ["|<", ">", "||", "[]", ">|"]
_BTN_W, _BTN_H, _GAP, _START_X = 46, 34, 8, 28
TRANSPORT_BTNS: list[tuple[str, pygame.Rect]] = [
    (lbl, pygame.Rect(_START_X + i * (_BTN_W + _GAP), 192, _BTN_W, _BTN_H))
    for i, lbl in enumerate(TRANSPORT_LABELS)
]