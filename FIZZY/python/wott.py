import sys
import argparse
from pathlib import Path
import numpy as np

from refnx.reduce import PlatypusReduce, ReductionOptions


def wott(
    r0,
    d0,
    start_end_time=None,
    event_folder=Path("Z:/cycle/current/data/histserv")
):
    pth = Path("Z:/cycle/current/data/sics")
    pth_ev = event_folder

    if r0 == "scratch.nx.hdf":
        pass
    else:
        r0 = f"PLP{r0:07d}.nx.hdf"

    d0 = f"PLP{d0:07d}.nx.hdf"
   
    rdo = ReductionOptions()
    if start_end_time is not None:
        start_time, end_time = start_end_time
        rdo = ReductionOptions(event_folder=pth_ev, eventmode=[start_time, end_time])
 
    # pth = Path("W:", "cycle", "171", "data", "sics")
    # 70021 70023, ~0.8 degrees
    d0 = PlatypusReduce(pth / d0)
    output = d0.reduce(pth / r0, save=False, **rdo)

    actual = d0.omega_corrected[0][0]
    nominal = d0.reflected_beam.cat.cat["omega"][0]
    return actual, nominal



if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Angle calculator")
 
    parser.add_argument("r0", help="Reflected beam angle")
    parser.add_argument("d0", help="Direct beam angle")

    parser.add_argument(
        "-s",
        "--start_time",
        type=float,
        help="epoch start time",
    )
    parser.add_argument(
        "-f",
        "--finish_time",
        type=float,
        help="epoch finish time",
    )
    parser.add_argument(
        "-p",
        "--histserv",
        type=str,
        default="Z:/cycle/current/data/histserv",
        help="Path where DAQ directory sits",
    )
  
    args = parser.parse_args()
    
    try:
        r0 = int(args.r0)
    except ValueError:
        r0 = 'scratch.nx.hdf'
    
    d0 = int(args.d0)

    start_time = finish_time = None
    if args.start_time is not None:
        start_time = float(args.start_time)
    if args.finish_time is not None:
        finish_time = float(args.finish_time)

    if start_time is not None and finish_time is not None:
        actual, nominal = wott(r0, d0, (start_time, finish_time), event_folder=args.histserv)
    else:
        actual, nominal = wott(r0, d0, event_folder=args.histserv)
