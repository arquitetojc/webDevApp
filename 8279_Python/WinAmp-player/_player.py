"""
The player brain.
"""
from pathlib import Path
import random
import pygame

class MusicPlayer:
  """Requires pygame.mixer to be initialized."""

  def __init__(self, default_folder: str = "./sample_songs"):
    self.tracks: list[Path] = []
    self.current_index: int = 0
    self.is_playing: bool = False
    self.is_paused: bool = False
    self.shuffle: bool = False
    self.volume: float = 0.8
    pygame.mixer.music.set_volume(self.volume)

    self.load_folder(default_folder, silent=True)

  # https://www.geeksforgeeks.org/python/python-property-decorator-property/
  # The @property decorator
  @property
  def is_active(self) -> bool:
    return self.is_playing and not self.is_paused

  @property
  def current_name(self) -> str | None:
    if not self.tracks:
      return None
    return self.tracks[self.current_index].stem

  def load_folder(self, folder_path: str, silent: bool = False) -> None:
    folder = Path(folder_path)
    if not folder.exists() or not folder.is_dir():
      if not silent:
        print(f"Folder not found: {folder}")
      return

    files = sorted(
        [p for p in folder.iterdir() if p.suffix.lower() == ".mp3"],
        key=lambda p: p.name.lower(),
    )
    if not files:
      if not silent:
        print(f"No MP3 files found in: {folder}")
      return

    self.tracks = files
    self.current_index = 0
    self.is_playing = False
    self.is_paused = False
    pygame.mixer.music.stop()

  def play_track(self, index: int | None = None) -> None:
    if not self.tracks:
      return

    if index is not None:
      self.current_index = index % len(self.tracks)

    track = self.tracks[self.current_index]
    try:
      pygame.mixer.music.load(str(track))
      pygame.mixer.music.play()
      self.is_playing = True
      self.is_paused = False
    except pygame.error as exc:
      print(f"Could not play {track.name}: {exc}")
      self.is_playing = False
      self.is_paused = False

  def toggle_pause(self) -> None:
    if not self.is_playing:
      self.play_track(self.current_index)
      return

    if self.is_paused:
      pygame.mixer.music.unpause()
      self.is_paused = False
    else:
      pygame.mixer.music.pause()
      self.is_paused = True

  def stop_music(self) -> None:
    pygame.mixer.music.stop()
    self.is_playing = False
    self.is_paused = False

  def next_track(self) -> None:
    if not self.tracks:
      return
    if self.shuffle and len(self.tracks) > 1:
      choices = [i for i in range(len(self.tracks)) if i != self.current_index]
      self.current_index = random.choice(choices)
    else:
      self.current_index = (self.current_index + 1) % len(self.tracks)
    self.play_track(self.current_index)

  def prev_track(self) -> None:
    if not self.tracks:
      return
    self.current_index = (self.current_index - 1) % len(self.tracks)
    self.play_track(self.current_index)

  def toggle_shuffle(self) -> None:
    self.shuffle = not self.shuffle

  def set_volume(self, ratio: float) -> None:
    self.volume = max(0.0, min(1.0, ratio))
    pygame.mixer.music.set_volume(self.volume)

  def track_finished(self) -> bool:
    """True when a song ended naturally (not paused/stopped by the user)."""
    return self.is_active and not pygame.mixer.music.get_busy()
