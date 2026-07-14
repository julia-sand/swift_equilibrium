import numpy as np
import math

import pandas as pd
import matplotlib.pyplot as plt

from plotscript import *

def running_cost_plot(file_name,file_out,models,methods,equil,plotter):
    
    #get parameter label from filename
    param_label = plotter.make_paramlabel(file_name)

    # Plotting the cumulants
    fig = plt.figure(figsize=(15, 8))#, constrained_layout=True)
    ax1 = fig.add_axes(rect = (0.1,0.1,0.8,0.8))
    Tf = 0 
    for model_type in models:
        for method in methods:
            
            df = plotter.get_data(model_type,method,equil,file_name=file_name,constrained_kappa="none")#constrained_kappa="constrained_kappa")
            
            g = plotter.get_g(file_name)
            Lambda = plotter.get_Lambda(file_name)#math.sqrt(2)
            epsilon = 1

            #compute costs
            times_vec = df.t.to_numpy()
            Tf = times_vec[-1]
            heat_fun = []
            work_fun = []
            for i in range(1,len(times_vec)+1):
                if i == len(times_vec):
                    mu1final = df.iloc[-1,1]
                    mu2final = df.iloc[-1,2]
                    mu3final = df.iloc[-1,3]
                else: 
                    mu1final = 0
                    mu2final = 0
                    mu3final = 0

                heat_fun.append(plotter.compute_heat(df.iloc[:i,:],file_name))
                #cost_fun = 
                work_fun.append(plotter.compute_work(df.iloc[:i,:],file_name,
                                    mu1final=mu1final,
                                    mu2final=mu2final,
                                    mu3final=mu3final))
            

            #df.x3.to_numpy()+g*plotter.get_Vfun(df,Lambda,g,model_type)
            plotter.plot_func(ax1,
                        times_vec,np.array(heat_fun),legendlabel=r"Heat, $\mathcal{Q}_t$")
            plotter.plot_func(ax1,
                        times_vec,np.array(work_fun),legendlabel=r"Work, $\mathcal{W}_t$",linestyle="dashed")

    # Adjust layout to prevent overlap
    plotter.format_ax(ax1,"Cost",Tf)
    ax1.legend()
    ax1.set_xlabel(r"$t$")
    #plt.figtext(0.5, 0.01, param_label, ha="center",  bbox={"facecolor":"orange", "alpha":0.5, "pad":5})
    plt.savefig(file_out,bbox_inches="tight")

    plt.close()

def swift_equilibrium_running_costs():
    #input file
    file_names = ["T2-0_Lambda3-0_eps1_g0-1.csv",
                   "T3-0_Lambda3-0_eps1_g0-1.csv",
                   "T4-0_Lambda3-0_eps1_g0-1.csv",
                   "T5-0_Lambda3-0_eps1_g0-1.csv",
                   "T6-0_Lambda3-0_eps1_g0-1.csv",
                   "T7-0_Lambda3-0_eps1_g0-1.csv",
                   "T8-0_Lambda3-0_eps1_g0-1.csv",
                   "T8-0_Lambda3-0_eps1_g0-1.csv",
                   "T10-0_Lambda3-0_eps1_g0-1.csv",
                   "T20-0_Lambda3-0_eps1_g0-1.csv",
                   "T30-0_Lambda3-0_eps1_g0-1.csv",
                   "T40-0_Lambda3-0_eps1_g0-1.csv",
                   "T50-0_Lambda3-0_eps1_g0-1.csv"]
    
    #list what methods to try to plot. all those where the available parameters
    #  exist 
    #will be plotted, otherwise the entry will be skipped.
    models = ["hard"] 
    methods = ["direct"]#["slowfast",
    plotter = PlotParams(mode="swift_equilibrium")

    for file_name in enumerate(file_names):
        #print(file_name)
        running_cost_plot(file_name[1],f"plots/runningcost_equil{file_name[0]}.png",models,methods,"equil",plotter)
        running_cost_plot(file_name[1],f"plots/runningcost_noneq{file_name[0]}.png",models,methods,"noneq",plotter)

def experimental_running_costs():
    #input file
    file_names = ["T2_Lambda2_alpha10_Q5_.csv",
                   "T3_Lambda2_alpha10_Q5_.csv",
                   "T4_Lambda2_alpha10_Q5_.csv",
                   "T5_Lambda2_alpha10_Q5_.csv",
                   "T6_Lambda2_alpha10_Q5_.csv",
                   "T7_Lambda2_alpha10_Q5_.csv",
                   "T8_Lambda2_alpha10_Q5_.csv",
                   "T9_Lambda2_alpha10_Q5_.csv",
                   "T10_Lambda2_alpha10_Q5_.csv",
                   "T11_Lambda2_alpha10_Q5_.csv",
                   "T12_Lambda2_alpha10_Q5_.csv",
                   "T15_Lambda2_alpha10_Q5_.csv",
                   "T20_Lambda2_alpha10_Q5_.csv",
                   "T30_Lambda2_alpha10_Q5_.csv",
                   "T40_Lambda2_alpha10_Q5_.csv",
                   "T50_Lambda2_alpha10_Q5_.csv",]
    
    models = ["hard"] 
    methods = ["direct"]

    plotter = PlotParams(mode="experimental")
    
    for file_name in enumerate(file_names):
        running_cost_plot(file_name[1],f"plots_test/1_runningcost_equil{file_name[0]}.png",models,methods,"equil",plotter)
        running_cost_plot(file_name[1],f"plots_test/1_runningcost_noneq{file_name[0]}.png",models,methods,"noneq",plotter)

if __name__=="__main__":
    #swift_equilibrium_running_costs()
    experimental_running_costs()