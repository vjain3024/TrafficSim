"""
data_analysis.py

This is the file that does the science. Everything before it produces
numbers. This one turns numbers into answers.

Two modes:
    one run    load a single saved run and look inside it
    many runs  load a batch and compare conditions

Usage:
    python data_analysis.py                       the batch
    python data_analysis.py raw_data/run_0001.npz one run
"""

import sys
import numpy as np
import matplotlib.pyplot as plt


# ---------------------------------------------------------------
# one run
# ---------------------------------------------------------------
def analyse_one(path):
    """Look at what happened inside a single run.

    in:  path to a saved run with full history
    out: prints numbers, saves plots

    The plot worth building first is the SPACE TIME DIAGRAM. Time on one
    axis, position along the road on the other, one line per car. Every
    car traces a diagonal line as it moves forward.

    When traffic is flowing, the lines are straight and parallel. When a
    jam forms, the lines bunch up into a dark stripe, and the stripe
    leans backwards, because the jam moves upstream while the cars move
    downstream.

    That single picture is the most convincing thing a traffic project
    can show. It is also how you check the simulation is doing something
    real rather than something broken.

    One catch: cars wrap from the end of the road back to the start,
    which draws a vertical line straight across the plot. You need to
    break the line at those points. numpy nan is the usual trick.

    Other things worth plotting for one run: speed over time, the slowest
    car over time, the distribution of gaps.
    """
    pass


# ---------------------------------------------------------------
# many runs
# ---------------------------------------------------------------
def analyse_batch(path="raw_data/batch.npz"):
    """Compare conditions across a whole batch.

    in:  path to a batch file
    out: prints a table, saves plots

    The main plot is the FUNDAMENTAL DIAGRAM: density on the x axis, flow
    on the y axis, one line per condition.

    It should rise, peak, and fall. Rising means adding cars adds
    throughput. Falling means adding cars destroys it. The peak is the
    capacity of the road, and where it sits is the answer to most of the
    questions we listed.

    ERROR BARS. every point is an average over many seeds, so it has a
    spread. plot it. a curve without error bars is an anecdote, and the
    first thing a judge will ask is how many runs it came from.

    The error bar you want is the standard error, which is the standard
    deviation divided by the square root of the number of runs. Not the
    standard deviation itself. Look up why.

    VALIDATION. once you have the human curve, find out what real highway
    lane capacity is. If your peak lands near it without you having tuned
    anything to make it, that is the strongest single result in the
    project: the model reproduces reality it was never told about. If it
    does not land near it, that is also a finding, and worth chasing down.
    """
    pass


def check_identity(table, columns):
    """Free correctness check.

    Flow should equal density times mean speed. It follows from the
    definitions, so it has to be true. If your measured numbers do not
    satisfy it, the measuring code is wrong.

    Watch the units. Flow in cars per hour, density in cars per km, speed
    in metres per second do not multiply together directly.

    Run this every time. It costs nothing and it catches a whole class of
    bug that is otherwise invisible.
    """
    pass


def analyse_convergence(path="raw_data/convergence.npz"):
    """Plot the running average against run count, and find where it
    flattens.

    in:  the convergence file
    out: a plot, and a number

    Read the number off the plot and write it in the log. That number is
    the answer to "how many runs", and it should be quoted in the writeup.
    """
    pass


if __name__ == "__main__":
    if len(sys.argv) > 1:
        analyse_one(sys.argv[1])
    else:
        analyse_convergence()
        analyse_batch()
