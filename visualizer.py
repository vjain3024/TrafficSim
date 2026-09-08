import sys
import numpy as np
import pygame as pg

PIXELS_PER_METER = 6
MARGIN = 40


def load(path):
    return np.load(path, allow_pickle=True).item()


def main(path):
    data = load(path)

    y = data["y"]
    lane = data["lane"]
    n_frames, n_cars = y.shape

    lane_w = data["lane_width"] * PIXELS_PER_METER
    road_w = data["n_lanes"] * lane_w
    height = int(data["road_length"] * PIXELS_PER_METER)
    width = int(MARGIN * 2 + road_w)

    pg.init()
    screen = pg.display.set_mode((width, height))
    clock = pg.time.Clock()

    frame = 0
    running = True
    while running:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                running = False

        screen.fill((25, 25, 25))
        pg.draw.rect(screen, (70, 70, 70), (MARGIN, 0, road_w, height))

        for i in range(n_cars):
            x = MARGIN + float(lane[frame, i]) * lane_w
            yy = float(y[frame, i]) * PIXELS_PER_METER
            pg.draw.rect(screen, (200, 60, 60), (int(x), int(yy), int(lane_w - 4), 20))

        pg.display.flip()
        clock.tick(data["record_hz"])

        frame = (frame + 1) % n_frames

    pg.quit()


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "raw_run_data/run_fake_CLAUDE.npy"
    main(path)