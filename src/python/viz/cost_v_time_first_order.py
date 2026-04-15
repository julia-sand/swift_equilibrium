
from cost_v_time import make_plot
from plotscript import PlotParams

def fig1_test():

    #input file
    file_names = [#"T2_Lambda2_alpha10_Q5_.csv",
                  #"T3_Lambda2_alpha10_Q5_.csv",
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
                  "T50_Lambda2_alpha10_Q5_.csv",
        ]

    model_type = "hard"
    method = "direct"
    constrained_kappa = "none"
    plotter = PlotParams("experimental")

    make_plot(plotter,file_names,model_type,method,constrained_kappa,"fig1_test_costs")

if __name__=="__main__":
   fig1_test()
