"""Exercise the bundled sprites without depending on the current directory."""

import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
LOAD_SPRITES = """
from pathlib import Path
from unittest.mock import patch

import pygame as py
from car import Car

cwd = Path.cwd()
py.init()
try:
    py.display.set_mode((64, 64))
    for index in range(4):
        with patch("car.random", return_value=index / 4):
            car = Car(0, 0, 0)
            assert car.img.get_size() == (69, 120)
            assert car.brake_img.get_size() == (69, 120)
    assert Path.cwd() == cwd
finally:
    py.quit()
"""


class TestSpritePaths(unittest.TestCase):
    def test_car_loads_sprites_from_any_working_directory(self):
        env = {
            **os.environ,
            "SDL_VIDEODRIVER": "dummy",
            "SDL_AUDIODRIVER": "dummy",
            "PYTHONPATH": str(ROOT),
            "PYTHONDONTWRITEBYTECODE": "1",
        }
        with tempfile.TemporaryDirectory() as other_directory:
            for cwd in (ROOT, Path(other_directory)):
                with self.subTest(cwd=cwd):
                    result = subprocess.run(
                        [sys.executable, "-c", LOAD_SPRITES],
                        cwd=cwd,
                        env=env,
                        capture_output=True,
                        text=True,
                        timeout=20,
                    )
                    self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == "__main__":
    unittest.main()
