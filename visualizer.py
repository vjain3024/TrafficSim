import sys
import numpy as np
import pygame as pg
from simulation_settings import SETTINGS, VISUALIZER_SETTINGS

PIXELS_PER_METER = VISUALIZER_SETTINGS["pixels_per_meter"]
MARGIN = VISUALIZER_SETTINGS["margin"]
ZOOM_MIN = VISUALIZER_SETTINGS["zoom_min"]
ZOOM_MAX = VISUALIZER_SETTINGS["zoom_max"]
ZOOM_STEP = VISUALIZER_SETTINGS["zoom_step"]


def load(path):
    path = path.strip().strip('"').strip("'")
    if "\r" in path or "\n" in path:
        raise ValueError("Path has a stray \\r or \\n - use forward slashes: raw_run_data/file.npy")
    return np.load(path, allow_pickle=True).item()


def geom(data, key):
    # run's own settings first, current SETTINGS as fallback for old files
    return data.get("settings", {}).get(key, SETTINGS.get(key))


def draw_dashed_line(screen, color, x, height, dash_px, gap_px, width_px):
    y = 0
    while y < height:
        pg.draw.rect(screen, color, (x, y, width_px, dash_px))
        y += dash_px + gap_px


def draw_road_markings(screen, n_lanes, lane_w, road_w, height, zoom,
                       line_width_m, dash_length_m, gap_length_m):
    width_px = max(1, round(line_width_m * zoom))
    dash_px = round(dash_length_m * zoom)
    gap_px = round(gap_length_m * zoom)
    lanes_per_dir = n_lanes // 2

    pg.draw.rect(screen, (255, 255, 255), (MARGIN, 0, width_px, height))
    pg.draw.rect(screen, (255, 255, 255), (MARGIN + road_w - width_px, 0, width_px, height))

    for i in range(1, n_lanes):
        if i == lanes_per_dir:
            continue
        x = MARGIN + i * lane_w
        draw_dashed_line(screen, (255, 255, 255), x, height, dash_px, gap_px, width_px)

    center_x = MARGIN + lanes_per_dir * lane_w
    pg.draw.rect(screen, (230, 200, 30), (center_x - width_px, 0, width_px * 2, height))


def main(path):
    data = load(path)

    y = data["y"]
    lane = data["lane"]
    direction = data.get("direction")
    n_frames, n_cars = y.shape
    n_lanes = data["n_lanes"]

    lane_width_m = geom(data, "lane_width")
    road_length_m = geom(data, "road_length")
    line_width_m = geom(data, "line_width")
    dash_length_m = geom(data, "line_dash_length")
    gap_length_m = geom(data, "line_gap_length")
    car_length_m = geom(data, "car_length")
    car_width_m = geom(data, "car_width")
    record_hz = geom(data, "record_hz")

    zoom = PIXELS_PER_METER

    pg.init()
    screen = pg.display.set_mode((100, 100), pg.RESIZABLE)
    clock = pg.time.Clock()

    frame = 0
    running = True
    while running:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                running = False
            elif event.type == pg.MOUSEWHEEL:
                zoom += event.y * ZOOM_STEP
                zoom = max(ZOOM_MIN, min(ZOOM_MAX, zoom))

        lane_w = lane_width_m * zoom
        road_w = n_lanes * lane_w
        height = int(road_length_m * zoom)
        width = int(MARGIN * 2 + road_w)
        if screen.get_size() != (width, height):
            screen = pg.display.set_mode((width, height), pg.RESIZABLE)

        screen.fill((25, 25, 25))
        pg.draw.rect(screen, (70, 70, 70), (MARGIN, 0, road_w, height))
        draw_road_markings(screen, n_lanes, lane_w, road_w, height, zoom,
                           line_width_m, dash_length_m, gap_length_m)

        car_len_px = round(car_length_m * zoom)
        car_wid_px = round(car_width_m * zoom)

        for i in range(n_cars):
            lane_x = MARGIN + float(lane[frame, i]) * lane_w
            x = lane_x + (lane_w - car_wid_px) / 2
            yy = float(y[frame, i]) * zoom
            color = (60, 130, 220) if direction is not None and direction[frame, i] < 0 else (200, 60, 60)
            pg.draw.rect(screen, color, (int(x), int(yy), car_wid_px, car_len_px))

        pg.display.flip()
        clock.tick(record_hz)

        frame = (frame + 1) % n_frames

    pg.quit()


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "raw_run_data/run_6lane_twoway_60cars.npy"
    main(path)