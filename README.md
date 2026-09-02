# TrafficSim

## Files

```
simulation_settings.py    settings and distributions
single_simulation.py      runs one simulation, writes raw data
multiple_simulations.py   runs many, writes a summary table
visualizer.py             loads one raw file, plays it back
data_analysis.py          plots and statistics
raw_data/                 output
```

## How they connect

```
simulation_settings.py
        |
        v
single_simulation.py  ------>  a saved run  ---------->  visualizer.py
        ^
        |
multiple_simulations.py  --->  a batch file  --------->  data_analysis.py
```

## The one rule

`single_simulation.py` must never import pygame, and neither must anything
it imports.

Thousands of runs happen with no window open. One pygame import in the
physics chain breaks that, and the whole file layout exists to prevent it.
Check it every time you add code.

## Where to start

Rough order. Get each one working before moving on.

1. Fill in `simulation_settings.py`. Most of it is deciding numbers and
   finding sources for them.
2. `find_leaders` and `gaps_to` in `single_simulation.py`. Test them on
   three cars where you can work out the answer by hand.
3. `human_decision`. One car following another. Watch it.
4. `run`. The loop that ties it together.
5. `visualizer.py`. Now you can see it.
6. `av_decision`. Now you have something to compare.
7. `multiple_simulations.py`, convergence first.
8. `data_analysis.py`.

Steps 1 to 5 are one project. Steps 6 to 8 are where it becomes science.

## Things you have to decide

Not decided yet, and they are yours to decide. Write down what you pick
and why, because the writeup will ask.

**What makes a self driving car different.** Not "it is better". What
specifically can it do that a human cannot? Seeing past the car in front?
Receiving exact speeds instead of guessing? Knowing the car ahead is about
to brake before it brakes? Cars agreeing on a speed together? Each of
these is a different claim and gives a different result.

**Whether to use a published car following model or write your own.**
Using one means your results compare to other people's. Writing your own
means you understand every term in it. Both are defensible.

**What one run saves.** Full history is about a megabyte per run and lets
you replay it. Summary is a few numbers and is what a big batch needs.
Probably both, at different times.

**What "unsafe" means.** Crashes are obvious but a decent model barely
ever crashes, so you may measure zero everywhere. Near misses, counted as
time-to-collision below some threshold, give you a real distribution.
Which one, and what threshold?

**How many lanes.** Cars carry a lane index from the start and following
works within a lane. Nothing changes lane yet. When it does, there are
published rules for that too.

## Sourcing

The distributions are the most important numbers in the project and the
first thing a judge will ask about. Every one needs a real source. Where a
number genuinely does not exist in the literature, say that, and explain
how you picked what you picked.

Keep the sources next to the numbers in `simulation_settings.py`, not in a
separate document. They will get lost otherwise.

## Log

Start a dated research log now, in this folder. Every session: what you
changed, what you ran, what the numbers were, what surprised you. Include
the things that did not work.

Starting one in month five is too late, and science fairs at the level
you are aiming for expect it.
