"""
simulation_settings.py

Everything that configures a run lives here. No other file should contain
a hard coded number.

Two kinds of things:

  SETTINGS       things we choose. Some stay the same across every run
                 we ever do. Others we deliberately change between
                 batches, and those are the independent variables.

  DISTRIBUTIONS  things drawn randomly, once per car, at the start of a
                 run. Different every run. This is the Monte Carlo part.

You need to decide which settings are fixed forever and which ones we
sweep. Mark them, because that distinction becomes a table in the writeup.
"""

import numpy as np


SETTINGS = {
    "seed": 12345,

    # ---- independent variables ----
    # the things we change between batches to see what happens
    "n_cars": 20,
    "driver_type": "human",      # "human" or "av"
    # what else belongs here? lanes? speed limit? decide.

    # ---- road ----
    "road_length": None,         # meters. how long should the road be?
                                 # think: how long does one car take to
                                 # cross it, and is that long enough to
                                 # see anything happen?
    "n_lanes": 1,
    "lane_width": None,          # look up a real number
    "speed_limit": None,         # m/s. pick a road type and match it.

    # ---- car geometry ----
    "car_length": None,          # meters. average car? or a distribution?
    "car_width": None,

    # ---- simulation ----
    "dt": None,                  # seconds per step. smaller is more
                                 # accurate and slower. try halving it and
                                 # see if your answers change. if they do,
                                 # it was too big.
    "duration": None,            # seconds of simulated traffic per run
    "warmup": None,              # seconds to throw away at the start.
                                 # cars begin evenly spaced, which is not
                                 # realistic, so the first stretch is an
                                 # artifact. how long until it settles?

    # ---- measurement ----
    # what do you need to record to answer the question?
}


# ---------------------------------------------------------------
# DISTRIBUTIONS
# ---------------------------------------------------------------
# These are the most important numbers in the whole project and they are
# the ones a judge will ask about. Every one needs a real source, not a
# guess. Find published values and write the source next to each one.
#
# Things to go find:
#
#   human reaction time      typical driver braking response. there is a
#                            lot of published data on this. what is the
#                            mean, and how much do people vary?
#
#   time headway             how many seconds of gap do drivers actually
#                            leave? this is measured on real roads.
#
#   comfortable acceleration what does a normal driver actually use, not
#                            what the car is capable of
#
#   comfortable braking      same. emergency braking is a different number.
#
#   max speed                do drivers target the speed limit, or above
#                            it? by how much? this is measurable.
#
#   standstill gap           space left bumper to bumper at a red light
#
#   self driving equivalents these are harder to source. some come from
#                            published specs, some from papers. where a
#                            number does not exist, say so and pick a
#                            defensible value.
#
# Format suggestion, change it if you prefer something else:
#
#   "name": ("normal", (mean, std), minimum_allowed)
#
# The minimum stops a draw producing something impossible, like a negative
# reaction time. Every distribution needs one.

DISTRIBUTIONS = {
    "human": {
        # "reaction_time": ("normal", (?, ?), ?),   source:
        # "headway":       ("normal", (?, ?), ?),   source:
        # "max_accel":     ("normal", (?, ?), ?),   source:
        # "comfort_brake": ("normal", (?, ?), ?),   source:
        # "max_speed":     ("normal", (?, ?), ?),   source:
        # "min_gap":       ("normal", (?, ?), ?),   source:
    },
    "av": {
        # same list. which of these should have zero spread, and which
        # should still vary? a fleet of identical software still drives
        # cars with different brakes and tires.
    },
}


def draw(rng, spec, n):
    """Pull n random values from one distribution entry.

    in:  rng   a seeded numpy random generator
         spec  one entry from DISTRIBUTIONS
         n     how many cars
    out: array of n values, none below the minimum

    Handle at least "normal" and "constant". Add others if you want them.
    """
    pass


def draw_all(rng, driver_type, n):
    """Build every per car property for one run.

    in:  rng, driver_type ("human" or "av"), n
    out: a dict of arrays, one array per property, each length n

    This is called once at the start of a run and never again. Cars keep
    the same personality for the whole simulation.
    """
    pass
