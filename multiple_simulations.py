"""
multiple_simulations.py

Runs many simulations and writes one summary table.

Two things vary between runs, and keeping them straight matters:

  RANDOMLY, every run
    each car draws its own reaction time, top speed, acceleration and so
    on. changing the seed changes all of those draws. this is the Monte
    Carlo part and it is what we average over.

  DELIBERATELY, between batches
    the settings we choose: number of cars, human or self driving. these
    are the independent variables. they change between batches, never
    inside one.

If those two get mixed up, you cannot tell whether a difference came from
the thing you changed or from luck.

No pygame anywhere in this file or anything it imports.
"""

import numpy as np
from simulation_settings import SETTINGS
from single_simulation import run


def sweep(out="raw_data/batch.npz"):
    """Run every combination of the independent variables.

    in:  whatever you decide to sweep over, and how many seeds each
    out: one file containing a table of results

    Shape: nested loops over the conditions, and inside those a loop over
    seeds. Each run produces one row.

    SEEDS. every run needs its own, and it needs to be recorded with the
    result. otherwise you cannot go back and reproduce run number 4721
    when it turns out to be the weird one. some scheme that guarantees
    uniqueness, like combining the batch number and the run number.

    TABLE LAYOUT. one row per run, one column per number. the settings
    that produced the run go in the row too, not just the results. a table
    you cannot trace back to its settings is useless.

    PROGRESS. a batch takes minutes. print something occasionally or you
    will not know if it is working or hung. printing the estimated time
    remaining is easy and worth it.

    ORDER OF LOOPS. does it matter? think about what happens if you stop
    the batch halfway through.
    """
    pass


def convergence(out="raw_data/convergence.npz"):
    """How many runs do we actually need?

    Run the same setting many times with different seeds. Record the
    result each time. Then look at the running average: the average of the
    first run, the first two, the first three, and so on.

    Early on it jumps around. At some point it stops moving. That point is
    how many runs we need, and it replaces the number we guessed.

    in:  a setting to test, and how many seeds
    out: the list of results, saved

    Do this BEFORE the big sweep. If the answer comes back at two hundred
    runs, the whole question of GPUs and optimisation disappears and we
    save months. If it comes back at fifty thousand, we need to think
    hard. Either way it is a measurement, not an assumption.

    Also worth reporting: how much do runs vary, as a percentage? That
    tells you how small an effect you can detect. If runs vary by 8% and
    the difference you are looking for is 3%, you need a lot of runs.
    """
    pass


if __name__ == "__main__":
    # convergence first, then the sweep.
    pass
