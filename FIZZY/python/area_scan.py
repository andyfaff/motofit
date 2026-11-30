import numpy as np

def write_2d_scan(z0, z_range, sth0, sth_range, sth_pnts, zspeed=0.1):
    with open("batch.txt", "w") as f:
        print('stopandprimedetector("UNLIMITED", 1)', file=f)
        print("wait(6)", file=f)

        print("startDetector()", file=f)
        print(f'start_hipadaba_logging("/sample/sztop;/sample/sth")', file=f)
     
        # gets initial positions into the log file.
        print(f'rel("sth", -0.1)', file=f)
        print(f'rel("sztop", {-z_range/2})', file=f)
        print(f'rel("sth", 0.1)', file=f)
        print('sics("newfile HISTOGRAM_XYT")', file=f)
        print("wait(4)", file=f)
        # saves the status page locally.
        print("create_local_daq()", file=f)
        
        up_down = 1
        print(f'sics("sztop speed {zspeed}")', file=f)
        sth = np.linspace(-sth_range/2, sth_range/2, sth_pnts)
        idx = np.argsort(np.abs(sth))
        sth = sth[idx] + sth0
        
        for i in sth:
            print(f'run("sth", {i})', file=f)
            print(f'run("sztop", {z_range/2 * up_down})', file=f)
            print('sics("save 0")', file=f)
            up_down *= -1
    
        print(f'stop_hipadaba_logging()', file=f)
        print(f'sics("sztop speed 0.1")', file=f)
        print(f'run("sztop", {z0})', file=f)
        print(f'run("sth", {sth0})', file=f)
        print(f'sics("histmem stop")', file=f)
        # print("stopdetector()")
