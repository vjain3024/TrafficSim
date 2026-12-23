"""
single_simulation.py

Runs exactly one simulation. Returns the results, and can save them.

RULE: this file must never import pygame. Batches of thousands of runs
happen with no window open. One pygame import anywhere in the physics
chain breaks that, and the whole file structure exists to prevent it.

The two driver algorithms live here. They are different algorithms, not
the same equation with different constants. A human watches one car and
reacts late. A self driving car sees more and reacts fast. Writing them
as one function with a switch would hide the thing we are trying to
measure.
"""

import random as random
import numpy as np
from simulation_settings import SETTINGS, draw_all
from simulation_settings import VISUALIZER_SETTINGS, draw_all
import matplotlib.pyplot as plt

rng = np.random.default_rng(SETTINGS["seed"])

n_frames = int(round(SETTINGS["duration"] / SETTINGS["dt"]))
y = np.zeros((n_frames, SETTINGS["n_cars"]), dtype=np.float32)
v = np.full((n_frames, SETTINGS["n_cars"]), 25, dtype=np.float32)
a = np.zeros((n_frames, SETTINGS["n_cars"]), dtype=np.float32)
gap_history = np.zeros((n_frames, SETTINGS["n_cars"]))
reaction = np.zeros((n_frames, SETTINGS["n_cars"]))
direction = np.ones((n_frames, SETTINGS["n_cars"]), dtype=np.int8)
lane = np.zeros((n_frames, SETTINGS["n_cars"]), dtype=np.int8) 
speedlimit_MPH = SETTINGS["speed_limit"] 
speedlimit_mps = speedlimit_MPH * 0.440704
maxAcc = np.full((SETTINGS["n_cars"]), 30, dtype=np.float32)
maxVel = rng.uniform(0, 3*speedlimit_mps, (SETTINGS["n_cars"]))
carMass = np.zeros((SETTINGS["n_cars"]), dtype=np.float32)
carMass[:] = np.random.uniform(1000 , 2500, carMass.shape)
density = 0
flow = 0
mean_speed = None
collisions = 0
near_misses = 0


# ---------------------------------------------------------------
# helpers
# ---------------------------------------------------------------
def find_leaders(y, lane, road_length, n_lanes):
    """For each car, which car is directly ahead of it in the same lane?

    in:  y            positions, array of n
         lane         lane index per car, array of n
         road_length  meters
         n_lanes
    out: array of n indices. leaders[3] is the index of the car in front
         of car 3.

    Two ways to do this:

      loop over every pair and find the nearest one ahead. simple, obvious,
      slow (n squared).

      sort the cars by position within each lane. then the car ahead is
      just the next one in sorted order, and the last car wraps around to
      the first. faster, and the sorting itself is the interesting part.

    Try the slow one first if it helps you see what is happening. Time
    both. Knowing how much faster the second one is, and at what car count
    it starts to matter, is worth writing down.

    Edge case: what if a car is alone in its lane? What is its leader?
    """
    n = len(y)
    leaders = np.full(n,-1, dtype=int)
    for i in range(n):
      best = 1000
      for j in range(n):
          dist = (y[j] - y[i]) % SETTINGS["road_length"]
          if 0 < dist and dist == min(best, dist) and lane[i] == lane[j]:
            best = dist
            leaders[i] = j
    return leaders


def gaps_to(y, leaders, road_length, car_length):
    """Bumper to bumper distance from each car to the one ahead.

    in:  y, leaders, road_length, car_length
    out: array of n distances

    Two things to get right:

      the road wraps around, so a car near the end of the road has a car
      near the start as its leader. the modulo operator handles this.

      subtract the car length, or you are measuring centre to centre, and
      cars will overlap by a whole car before the gap reaches zero.

    A negative gap means the cars are overlapping. That is a collision.
    """
    gaps = np.full(len(y), 1000.0)
    for i in range(len(y)):
        if leaders[i] != -1:
            gaps[i] = (y[leaders[i]] - y[i]) % road_length - car_length
    return gaps


# ---------------------------------------------------------------
# the driver algorithms
# ---------------------------------------------------------------
def human_decision(y, v, lane, props, cfg):
    """What acceleration does each human driver want right now?

    in:  y, v, lane   current state
         props        the per car properties drawn at the start
         cfg          settings
    out: wanted acceleration, array of n
         plus whatever else the caller needs for measuring

    What a human can see:
      the car directly in front, and roughly how fast it is going
      their own speed

    What a human cannot see:
      through the car in front
      the exact speed of anything, only an estimate from watching

    The decision itself: speed up if there is room and you are below your
    preferred speed, slow down if the gap is smaller than the gap you want.
    The gap you want grows with speed.

    You could write your own rule for this, or use a published model.
    Look up the Intelligent Driver Model. It is the standard one and using
    it means your results can be compared to other people's. Writing your
    own means you understand every term. Both are defensible. Pick one and
    justify it.

    Reaction time is NOT applied here. This function answers "what does the
    driver want, given what they can see right now". The delay is applied
    by whoever calls this. Keeping those separate makes it much easier to
    test whether the delay is what causes jams: set it to zero and see.
    """
    pass


def av_decision(y, v, lane, props, cfg):
    """What acceleration does each self driving car want right now?

    Same inputs and outputs as human_decision.

    The interesting question is what to give it that a human does not have.
    Some options, roughly in order of how strong a claim they make:

      it sees two or more cars ahead, because they broadcast their position
      it receives exact speeds instead of estimating them
      it receives the car ahead's braking intent before the car actually
        brakes
      cars coordinate: a group agrees on a speed together

    Each of these is a different claim about what self driving buys you.
    Pick one to start with. Write down which one, because it changes what
    the result means. "Self driving is better" is not a finding. "Seeing
    two cars ahead instead of one raises capacity by X" is.

    Also decide: does the AV still have a reaction time? A computer is not
    instant. What is a defensible number, and where did you get it?
    """
    pass



# ---------------------------------------------------------------
# the run
# ---------------------------------------------------------------
def run(cfg=None, save_history=True):
    t = 0
    dt = SETTINGS["dt"]
    duration = SETTINGS["duration"]
    frame = 1

    y[0] = rng.uniform(0, SETTINGS["road_length"], SETTINGS["n_cars"])
    v[0] = rng.uniform(0, maxVel, SETTINGS["n_cars"])
    a[0] = rng.uniform(-1, 1, SETTINGS["n_cars"])

    while frame < n_frames:
      leaders = find_leaders(y[frame-1], lane[frame-1], SETTINGS["road_length"], SETTINGS["n_lanes"])
      gaps = gaps_to(y[frame-1], leaders, SETTINGS["road_length"], SETTINGS["car_length"])

      gap_history[frame-1] = gaps
      
      for car in range(SETTINGS["n_cars"]):
        currentcar_fg = gaps[car]
        currentcar_acc = 0

        if(currentcar_fg >= 8) : currentcar_acc = maxAcc[car]
        elif(4 < currentcar_fg  and currentcar_fg < 8) : currentcar_acc = 0
        else : currentcar_acc = -maxAcc[car]

        a[frame][car] = currentcar_acc
        new_speed = v[frame - 1][car] + a[frame][car]*dt
        new_speed = max(new_speed, 0)
        new_speed = min(new_speed, maxVel[car])
        v[frame][car] = new_speed
        y[frame][car] = (y[frame - 1][car] + v[frame][car]*dt) % SETTINGS["road_length"]

      #print(f"TIME {t:.2f}")
      t += dt
      frame += 1

    print("Smallest gap:", gap_history[:-1].min())
    print("Lowest speed:", v.min())
    time = np.arange(n_frames) * dt
    plt.figure(figsize=(8, 10))

    plt.subplot(3, 1, 1)
    plt.plot(time, v)
    plt.ylabel("Speed (m/s)")

    plt.subplot(3, 1, 2)
    plt.plot(time[:-1], gap_history[:-1])
    plt.ylabel("Gap (m)")

    plt.subplot(3, 1, 3)
    plt.plot(time, y, ".", markersize=1)
    plt.ylabel("Position (m)")
    plt.xlabel("Time (s)")

    plt.savefig("plots_" + str(SETTINGS["n_cars"]) + "cars.png")


# ---------------------------------------------------------------
# measurement
# ---------------------------------------------------------------
# What does one run need to report? Some candidates:
#
#   density        cars per km. you already know this from the settings,
#                  it does not need measuring.
#
#   flow           cars per hour past a fixed point. this does need
#                  measuring. pick a line on the road and count crossings.
#                  watch out: when a car wraps from the end of the road
#                  back to the start, it will look like it crossed the
#                  line. handle that.
#
#   mean speed     easy. but is the average over time, or over cars, or
#                  both? they are not the same.
#
#   safety         crashes are the obvious one, but a good car following
#                  model almost never crashes, so you may measure zero
#                  everywhere and learn nothing. an alternative is to
#                  count near misses: how often does time-to-collision
#                  drop below some threshold. decide which you want and
#                  what threshold.
#
#   energy         needs a fuel model. worth it, or a distraction?
#
# There is a free correctness check available: flow should equal density
# times mean speed. If your measured numbers do not satisfy that, the
# measuring code is wrong, not the traffic. Build that check in early.


def save(path):
    
    """Write one run to disk.

    Decide the format. .npy holds exactly one array, which is awkward when
    a run produces several arrays plus some metadata. np.savez and
    np.savez_compressed write several named arrays into one file and are
    still numpy native and fast. Or write two files. Or something else.

    Decide also WHAT to save, and this is a real decision:

      full history    every car's position and speed at every recorded
                      frame. lets you replay the run and look at it
                      closely afterwards. roughly a megabyte per run.
                      fine for ten runs, not for ten thousand.

      summary only    the handful of numbers above. tiny. this is what a
                      big batch should write.

    Probably you want both, at different times. Work out how.

    How often should a frame be recorded? The physics might run at 120
    steps per second but nobody can watch that. Saving every step makes
    files ten times bigger for no benefit.
    """

    """seed is used to get different random numbers"""

    settings = {
      "seed" : SETTINGS["seed"],
      "road_type" : SETTINGS["road_type"], 
      "n_cars" : SETTINGS["n_cars"], 
      "n_lanes" : SETTINGS["n_lanes"],
      "road_length" : SETTINGS["road_length"],
      "lane_width" : SETTINGS["lane_width"],
      "record_hz" : VISUALIZER_SETTINGS["record_hz"],
      "duration" : SETTINGS["duration"],
      "line_width": SETTINGS["line_width"],
      "line_dash_length" : SETTINGS["line_dash_length"],
      "line_gap_length" : SETTINGS["line_gap_length"]
    }

   
    
    run = {
      "y": y,
      "v": v,
      "lane": lane,
      "direction": direction,
      "settings": settings,
      "n_cars": SETTINGS["n_cars"],
      "n_lanes": SETTINGS["n_lanes"],
      "driver_type": SETTINGS["driver_type"],
      "road_length": SETTINGS["road_length"],
      "car_length": SETTINGS["car_length"],
      "car_width": SETTINGS["car_width"],
      "lane_width": SETTINGS["line_width"],
      "record_hz": VISUALIZER_SETTINGS["record_hz"],
      "density": density,
      "flow": flow,
      "mean_speed": mean_speed,
      "collisions": collisions,
      "near_misses": near_misses
    }
    np.save(path, run)
    pass



if __name__ == "__main__":
    # Run once, save it, print what happened.
    #
    # Time it while you are here. Wrap the run in time.time() and print
    # the elapsed seconds. That single number decides whether we ever need
    # to think about the GPU. If one run takes a couple of seconds, a
    # thousand runs is under an hour and the whole optimisation question
    # goes away.
    run()
    filename = str(SETTINGS["n_cars"]) + "C_S" + str(SETTINGS["seed"]) + "_" + str(SETTINGS["n_lanes"]) + "L_" + SETTINGS["road_type"]
    save("raw_run_data/" + filename)

    pass
