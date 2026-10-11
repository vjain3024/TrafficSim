# simulation_settings.py
# Citations: see CITATIONS.txt, numbered.

import numpy as np


def rand_normal(rng, mean, std, n):
    return rng.normal(mean, std, n)


def rand_lognormal(rng, mu, sigma, n):
    return rng.lognormal(mu, sigma, n)


def rand_uniform(rng, low, high, n):
    return rng.uniform(low, high, n)


def rand_exponential(rng, scale, n):
    return rng.exponential(scale, n)


def rand_poisson(rng, lam, n):
    return rng.poisson(lam, n)


SETTINGS = {
    "seed": 12345,

    "n_cars": 20,
    "driver_type": "human",

    "road_type" : 'one_way',
    "road_length": 500.0,
    "n_lanes": 1,
    "lane_width": 3.66,          # CITATIONS 1
    "line_width": 0.10,          # CITATIONS 2
    "line_dash_length": 3.0,     # CITATIONS 2
    "line_gap_length": 9.1,      # CITATIONS 2
    "speed_limit": 29.0,

    "car_length": 4.5,
    "car_width": 1.8,

    "dt": 1.0 / 60.0,
    "duration": 300.0,
    "warmup": 60.0,
    "ttc_threshold": 5.0,        # CITATIONS 15
}


VISUALIZER_SETTINGS = {
    "pixels_per_meter": 6,
    "margin": 40,
    "zoom_min": 1.0,
    "zoom_max": 30.0,
    "zoom_step": 1.0,
    "record_hz" : 30
}


DISTRIBUTIONS = {
    "reaction_time_vigyaant": {"type": "exgaussian", "params": (0.45, 0.10, 0.30), "floor": 0.05, "citation": 3},
    "reaction_time_human":    {"type": "lognormal",  "params": (np.log(1.25), 0.25), "floor": 0.2, "citation": 4},
    "reaction_time_av":       {"type": "normal",     "params": (0.15, 0.03), "floor": 0.05, "citation": 17},

    "headway_human": {"type": "lognormal", "params": (0.4226, 0.4365), "floor": 0.2, "citation": 5},
    "headway_av":    {"type": "normal",    "params": (0.6, 0.05), "floor": 0.2, "citation": 17},

    "max_accel_human": {"type": "normal", "params": (1.5, 0.3), "floor": 0.3, "citation": 7},
    "max_accel_av":    {"type": "normal", "params": (1.5, 0.05), "floor": 0.3, "citation": 17},
    "top_accel_capability_t060": {"type": "lognormal", "params": (np.log(7.8), 0.28), "floor": 2.5, "citation": 10},

    "comfort_brake_human": {"type": "normal", "params": (1.8, 0.35), "floor": 0.5, "citation": 8},
    "comfort_brake_av":    {"type": "normal", "params": (2.0, 0.4), "floor": 0.5, "citation": 9},

    "speed_factor_human": {"type": "normal", "params": (1.05, 0.08), "floor": 0.5, "citation": 13},
    "speed_factor_av":    {"type": "normal", "params": (1.0, 0.01), "floor": 0.5, "citation": 17},

    "min_gap":  {"type": "normal",    "params": (2.0, 0.4), "floor": 0.5, "citation": 16},
    "mass_lbs": {"type": "lognormal", "params": (np.log(4150), 0.22), "floor": 1500, "citation": 12},
}


def draw(name, n, rng):
    entry = DISTRIBUTIONS[name]
    kind = entry["type"]
    p = entry["params"]

    if kind == "normal":
        values = rand_normal(rng, p[0], p[1], n)
    elif kind == "lognormal":
        values = rand_lognormal(rng, p[0], p[1], n)
    elif kind == "uniform":
        values = rand_uniform(rng, p[0], p[1], n)
    elif kind == "exponential":
        values = rand_exponential(rng, p[0], n)
    elif kind == "poisson":
        values = rand_poisson(rng, p[0], n)
    elif kind == "exgaussian":
        mu, sigma, exp_scale = p
        values = rand_normal(rng, mu, sigma, n) + rand_exponential(rng, exp_scale, n)
    else:
        raise ValueError(f"unknown distribution type: {kind}")

    return np.maximum(values, entry["floor"])


def draw_all(driver_type, n, cfg, rng):
    # template - real per-run setup belongs in single_simulation.py's run()
    pass