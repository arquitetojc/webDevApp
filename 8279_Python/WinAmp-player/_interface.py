"""Rendering: bevels, spectrum visualizer and the full player window."""
import random
import pygame

import _theme as t
from _player import MusicPlayer


class Renderer:
  def __init__(self, screen: pygame.Surface):
    self.screen = screen

    # Monospace fonts give that crisp retro readout feel
    self.title_font = pygame.font.SysFont("consolas", 16, bold=True)
    self.ui_font = pygame.font.SysFont("consolas", 13, bold=True)
    self.small_font = pygame.font.SysFont("consolas", 11, bold=True)

    self.bar_levels = [0.0] * t.NUM_BARS

  # ---------- helpers ----------
  def _draw_bevel_box(
      self,
      rect: pygame.Rect,
      fill: tuple[int, int, int],
      sunken: bool = False,
  ) -> None:
    pygame.draw.rect(self.screen, fill, rect)
    top_left = t.BEVEL_DARK if sunken else t.BEVEL_LIGHT
    bottom_right = t.BEVEL_LIGHT if sunken else t.BEVEL_DARK
    pygame.draw.line(self.screen, top_left, rect.topleft, rect.topright, 2)
    pygame.draw.line(self.screen, top_left, rect.topleft, rect.bottomleft, 2)
    pygame.draw.line(
        self.screen, bottom_right, rect.bottomleft, rect.bottomright, 2
    )
    pygame.draw.line(
        self.screen, bottom_right, rect.topright, rect.bottomright, 2
    )

  def _blit_centered(self, surf: pygame.Surface, rect: pygame.Rect) -> None:
    self.screen.blit(
        surf,
        (rect.centerx - surf.get_width() // 2,
         rect.centery - surf.get_height() // 2),
    )

  # ---------- visualizer ----------
  def update_visualizer(self, player: MusicPlayer) -> None:
    active = player.is_active
    for i in range(t.NUM_BARS):
      if active:
        target = random.uniform(0.15, 1.0) * (0.5 + 0.5 * player.volume)
        self.bar_levels[i] = self.bar_levels[i] * 0.55 + target * 0.45
      else:
        self.bar_levels[i] = max(0.0, self.bar_levels[i] * 0.82 - 0.04)

  def _draw_visualizer(self) -> None:
    spec = t.SPEC_RECT
    self._draw_bevel_box(spec, t.SCREEN_BG, sunken=True)

    pad_x, pad_y = 8, 8
    inner_w = spec.width - pad_x * 2
    inner_h = spec.height - pad_y * 2
    col_w = inner_w // t.NUM_BARS
    bar_w = max(3, col_w - 2)
    seg_h = 4
    seg_gap = 2
    max_segs = inner_h // (seg_h + seg_gap)

    for i, level in enumerate(self.bar_levels):
      lit = int(round(level * max_segs))
      x = spec.x + pad_x + i * col_w
      for s in range(max_segs):
        y = spec.bottom - pad_y - (s + 1) * (seg_h + seg_gap)
        if s < lit:
          if s >= max_segs - 3:
            color = t.RED
          elif s >= max_segs - 6:
            color = t.GOLD_BAR
          else:
            color = t.GREEN_BRIGHT
        else:
          color = t.GREEN_DIM
        pygame.draw.rect(self.screen, color, (x, y, bar_w, seg_h))

  # ---------- window sections ----------
  def _draw_title_bar(self) -> None:
    pygame.draw.rect(self.screen, t.PANEL_DARK, t.TITLE_BAR)
    for y in (30, 37):
      pygame.draw.line(self.screen, t.GOLD_BAR, (32, y), (195, y), 2)
      pygame.draw.line(
          self.screen, t.GOLD_BAR, (355, y), (t.WIDTH - 32, y), 2
      )
    title_surf = self.title_font.render("WINAMP", True, t.WHITE)
    self.screen.blit(
        title_surf,
        (t.WIDTH // 2 - title_surf.get_width() // 2, t.TITLE_BAR.y + 4),
    )

  def _draw_song_info(self, player: MusicPlayer) -> None:
    self._draw_bevel_box(t.SONG_BOX, t.SCREEN_BG, sunken=True)
    self.screen.blit(
        self.ui_font.render("SONG", True, t.TEXT_GRAY), (192, 65)
    )

    name = player.current_name
    if name is not None:
      display_str = f"{player.current_index + 1}. {name}".upper()[:26]
    else:
      display_str = "NO MP3 LOADED"

    song_surf = self.ui_font.render(display_str, True, t.GREEN_BRIGHT)
    self.screen.blit(song_surf, (t.SONG_BOX.x + 8, t.SONG_BOX.y + 7))

    status = (
        "PAUSED"
        if player.is_paused
        else ("PLAYING" if player.is_playing else "STOPPED")
    )
    mode_text = f"STATUS: {status}   STEREO"
    self.screen.blit(
        self.small_font.render(mode_text, True, t.TEXT_GRAY), (192, 97)
    )

  def _draw_volume(self, player: MusicPlayer) -> None:
    track = t.VOL_TRACK_RECT
    self.screen.blit(
        self.ui_font.render("VOLUME", True, t.TEXT_GRAY), (192, 123)
    )
    pygame.draw.rect(self.screen, t.SCREEN_BG, track)
    filled_w = int(track.width * player.volume)
    pygame.draw.rect(
        self.screen, t.ORANGE_SLIDER, (track.x, track.y, filled_w, track.height)
    )
    thumb_rect = pygame.Rect(track.x + filled_w - 7, track.y - 6, 14, 20)
    self._draw_bevel_box(thumb_rect, t.BTN_FACE, sunken=False)
    pygame.draw.line(
        self.screen, t.WHITE,
        (thumb_rect.centerx, thumb_rect.y + 4),
        (thumb_rect.centerx, thumb_rect.bottom - 4), 2,
    )

  def _draw_buttons(self, player: MusicPlayer) -> None:
    # Transport
    for lbl, rect in t.TRANSPORT_BTNS:
      is_lit = (
          (lbl == ">" and player.is_active)
          or (lbl == "||" and player.is_paused)
      )
      self._draw_bevel_box(
          rect, t.BTN_ACTIVE if is_lit else t.BTN_FACE, sunken=is_lit
      )
      color = t.GREEN_BRIGHT if is_lit else t.WHITE
      self._blit_centered(self.ui_font.render(lbl, True, color), rect)

    # Shuffle
    sh = t.SHUFFLE_RECT
    self._draw_bevel_box(
        sh, t.BTN_ACTIVE if player.shuffle else t.BTN_FACE, sunken=player.shuffle
    )
    led = t.GREEN_BRIGHT if player.shuffle else t.GREEN_DIM
    pygame.draw.rect(self.screen, led, (sh.x + 8, sh.y + 11, 8, 12))
    shuf_surf = self.small_font.render("SHUFFLE", True, t.WHITE)
    self.screen.blit(
        shuf_surf, (sh.x + 24, sh.centery - shuf_surf.get_height() // 2)
    )

  # ---------- public ----------
  def draw(self, player: MusicPlayer) -> None:
    self.screen.fill(t.BG_OUTER)
    self._draw_bevel_box(t.WIN_RECT, t.PANEL_DARK, sunken=False)
    self._draw_title_bar()
    self._draw_visualizer()
    self._draw_song_info(player)
    self._draw_volume(player)
    self._draw_bevel_box(t.PROG_RECT, t.SCREEN_BG, sunken=True)
    self._draw_buttons(player)