"""
visualizer.py

Loads one saved run and plays it back on screen.

Nothing here calculates physics. The simulation already finished. This
file only draws what was recorded. That is why the batch runner can do
thousands of runs without ever opening a window.

Usage:
    python visualizer.py raw_data/run_0001.npz
"""

import sys
import numpy as np
import pygame as pg


# Drawing constants. Zoom, colours, margins. Put them here, not buried in
# the drawing code.
PIXELS_PER_METER = 6


def load(path):
    """Read a saved run back into memory.

    in:  path to a saved file
    out: whatever structure you decided on in single_simulation.save

    Should be about two lines. If it is more than that, the save format is
    too complicated.
    """
    pass


def draw_road(screen, meta):
    """Draw the road surface, edges and lane dividers.

    in:  the pygame screen, and enough metadata to know how many lanes
         there are and how long the road is
    out: nothing, it draws

    Lane count comes from the saved data, not from a constant here. A run
    with three lanes should draw three lanes without editing this file.

    Dashed lines between lanes, solid lines at the edges. That is the real
    convention and it makes the picture readable immediately.
    """
    pass


def draw_cars(screen, frame_data, meta):
    """Draw every car at one instant.

    in:  the screen, one frame of positions, and metadata for sizes
    out: nothing

    Colour is a choice. Some options:
      by driver type, so human and self driving runs look different
      by speed, so stopped cars stand out and jams are visible instantly
      both

    Rectangles for now. Car sprites later, once the rest works.
    """
    pass


def main(path):
    """Play the run back.

    Rough shape:
      load the file
      set up a pygame window sized to the road
      loop:
        handle events
        draw the road
        draw the cars at the current frame
        flip
        advance the frame

    Worth adding, roughly in order of usefulness:
      pause
      step forward and back one frame while paused
      restart
      a text panel showing what run this is and what is happening

    Being able to pause and step is genuinely useful for debugging. When
    something looks wrong you will want to stop and stare at it.
    """
    pass


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "raw_data/run_0001.npz"
    main(path)
