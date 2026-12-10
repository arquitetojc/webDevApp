"""Entry point: window setup, input handling and the main loop."""
import pygame
import _theme as t
from _player import MusicPlayer
from _interface import Renderer

class WinampApp:
  def __init__(self, default_folder: str = "./sample_songs"):
    pygame.init()
    pygame.mixer.init()

    self.screen = pygame.display.set_mode((t.WIDTH, t.HEIGHT))
    pygame.display.set_caption("WINAMP - Python Edition")
    self.clock = pygame.time.Clock()
    
    # Calling my external codes
    self.player = MusicPlayer(default_folder)
    self.renderer = Renderer(self.screen)

    self.vol_hit_rect = t.VOL_TRACK_RECT.inflate(16, 20)
    
  # Volume control
  def _volume_from_x(self, x: int) -> float:
    return (x - t.VOL_TRACK_RECT.x) / t.VOL_TRACK_RECT.width

  def _handle_click(self, pos: tuple[int, int]) -> None:
    if self.vol_hit_rect.collidepoint(pos):
      self.player.set_volume(self._volume_from_x(pos[0]))
      return

    for lbl, rect in t.TRANSPORT_BTNS:
      if rect.collidepoint(pos):
        if lbl == "|<":
          self.player.prev_track()
        elif lbl == ">":
          self.player.play_track(self.player.current_index)
        elif lbl == "||":
          self.player.toggle_pause()
        elif lbl == "[]":
          self.player.stop_music()
        elif lbl == ">|":
          self.player.next_track()
        return

    if t.SHUFFLE_RECT.collidepoint(pos):
      self.player.toggle_shuffle()

  def run(self) -> None:
    running = True
    dragging_volume = False

    while running:
      for event in pygame.event.get():
        if event.type == pygame.QUIT:
          running = False
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
          if self.vol_hit_rect.collidepoint(event.pos):
            dragging_volume = True
          self._handle_click(event.pos)
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
          dragging_volume = False
        elif event.type == pygame.MOUSEMOTION and dragging_volume:
          self.player.set_volume(self._volume_from_x(event.pos[0]))

      # Play next song on the folder
      if self.player.track_finished():
        self.player.next_track()

      self.renderer.update_visualizer(self.player)
      self.renderer.draw(self.player)
      pygame.display.flip()
      self.clock.tick(t.FPS)

    pygame.mixer.music.stop()
    pygame.mixer.quit()
    pygame.quit()

if __name__ == "__main__":
  WinampApp(default_folder="./sample_songs").run()
