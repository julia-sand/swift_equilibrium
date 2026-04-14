import os

import numpy as np
import pandas as pd

from plotscript import PlotParams 

"""verifies boundary conditions of the given csv file"""

if __name__=="__main__":

    directory = os.fsencode("results/harmonic/noneq/indirect")
    plotter = PlotParams()

    for file in os.listdir(directory):
        filename = os.fsdecode(file)
        param_label = plotter.make_paramlabel("results/harmonic/noneq/indirect/"+filename)
        df = pd.read_csv("results/harmonic/noneq/indirect/"+filename)

        match_bc = np.max([np.abs(df.y4.to_numpy()[-1] - (-df.x1.to_numpy()[-1]/2)),
                                np.abs(df.x1.to_numpy()[0] - 1),
                                np.abs(df.x2.to_numpy()[0] - 0),
                                np.abs(df.x3.to_numpy()[0] - 1)])
        print(rf"{param_label}")
        print(f"BC: {match_bc}")

    
