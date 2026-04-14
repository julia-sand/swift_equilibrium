import numpy as np
import matplotlib.pyplot as plt

from plotscript import PlotParams,save_figs #contains the plotting functions
from cumulants import plot_all_cumulants,plot_results


def make_legend_fig56(fig):
    """manually reorder legend entries for better presentation
    args:
        handles: legend handles
        labels: legend labels
        fig: figure to plot legend
    """
    ax = fig.axes[-1] if fig.axes else None
    handles,labels = ax.get_legend_handles_labels()
    
    handles = np.concatenate((handles[::2],handles[1::2]),axis=0)
    labels = np.concatenate((labels[::2],labels[1::2]),axis=0)

    make_legend(fig,handles,labels)


def make_legend_fig1(fig):
    ax = fig.axes[-1] if fig.axes else None
    handles,labels = ax.get_legend_handles_labels()
    
    handles1 = [x for i,x in enumerate(handles) if i!=1] 
    labels1 = [x for i,x in enumerate(labels) if i!=1] 
    handles = np.concatenate(([handles[1]],handles1),axis=0)
    labels = np.concatenate(([labels[1]],labels1),axis=0)

    make_legend(fig,handles,labels)

def adjust_subplot_fig1(gs):
    plt.subplot(gs[0,:2]).set_ylim((0.86,1.06))
    plt.subplot(gs[0,2:4]).set_ylim((0.96,2.16))
    plt.subplot(gs[0,4:]).set_ylim((-0.27,0.43))
    plt.subplot(gs[1,3:]).set_ylim((-41,41))
    plt.subplot(gs[1,:3]).set_ylim((-0.47,1.31))

def adjust_subplot_fig2(gs):
    plt.subplot(gs[0,:2]).set_ylim((0.87,1.06))
    plt.subplot(gs[0,2:4]).set_ylim((0.94,2.17))
    plt.subplot(gs[0,4:]).set_ylim((-0.27,0.43))
    plt.subplot(gs[1,3:]).set_ylim((-13,13))
    plt.subplot(gs[1,:3]).set_ylim((-0.84,1.54))

def adjust_subplot_fig3(gs):
    plt.subplot(gs[0,:2]).set_ylim((0.95,1.32))
    plt.subplot(gs[0,2:4]).set_ylim((0.31,1.21))
    plt.subplot(gs[0,4:]).set_ylim((-0.25,0.12))
    plt.subplot(gs[1,:3]).set_ylim((0.77,2.8))
    plt.subplot(gs[1,3:]).set_ylim((-10,10))

def adjust_subplot_fig5(gs):
    plt.subplot(gs[0,:3]).set_ylim((0.88,1.03))
    plt.subplot(gs[0,3:]).set_ylim((0.92,2.17))
    plt.subplot(gs[1,3:]).set_ylim((0.07,1.21))
    plt.subplot(gs[1,:3]).set_ylim((-0.21,0.27))

def adjust_subplot_fig6(gs):
    plt.subplot(gs[0,:3]).set_ylim((0.88,1.04))
    plt.subplot(gs[0,3:]).set_ylim((0.92,2.18))
    plt.subplot(gs[1,3:]).set_ylim((-0.25,1.35))
    plt.subplot(gs[1,:3]).set_ylim((-0.22,0.28))

def adjust_subplot_fig7(gs):
    #reset all ylims
    plt.subplot(gs[1,3:]).set_ylim((-130,40))
    plt.subplot(gs[1,:3]).set_ylim((-9,4))
    plt.subplot(gs[0,:2]).set_ylim((0.7,1.4))
    plt.subplot(gs[0,2:4]).set_ylim((0.9,2.6))
    plt.subplot(gs[0,4:]).set_ylim((-1.2,1.4))
    plt.subplot(gs[1,3:]).yaxis.set_label_coords(-0.12,0.5)

def adjust_subplot_fig8(gs):
    #reset all ylims
    plt.subplot(gs[1,3:]).set_ylim((-12,5.2))
    plt.subplot(gs[1,:3]).set_ylim((-0.52,1.72))
    plt.subplot(gs[0,:2]).set_ylim((0.88,1.32))
    plt.subplot(gs[0,2:4]).set_ylim((0.7,4.62))
    plt.subplot(gs[0,4:]).set_ylim((-0.55,0.25))
    plt.subplot(gs[1,3:]).yaxis.set_label_coords(-0.12,0.5)


def fig1():
    file_names =  ["T3-0_Lambda1-4_eps1_g0-01.csv","T3-0_Lambda1-4_eps1_g0-001.csv","T3-0_Lambda1-4_eps1_g0-0001.csv"]
    models = ["harmonic"] #"harmonic",
    methods = ["slowfast","direct"] #["slowfast","direct","indirect"]
    fig_out = plot_result(models,methods,file_names, ["equil"],"none",adjust_subplot_fig1,make_legend_fig1)
    make_legend_fig1(fig_out)
    
    save_figs(fig_out,"fig1")
    plt.close()

def fig2():
    file_names =  ["T3-0_Lambda9-0_eps1_g0-001.csv","T3-0_Lambda9-0_eps1_g0-0.csv"]
    models = ["log","hard"] #"harmonic",
    methods = ["direct","indirect"]
    fig_out = plot_result(models,methods,file_names, ["equil"],"none",adjust_subplot_fig2)
    make_legend(fig_out)

    save_figs(fig_out,"fig2")

    plt.close()

def fig3():
    file_names =  ["T3-0_Lambda1-4_eps1_g0-01.csv"]
    models = ["harmonic"] #"harmonic",
    methods = ["direct","indirect"]
    fig_out = plot_result(models,methods,file_names, ["equil"],"contract",adjust_subplot_fig3)
    make_legend(fig_out)
    save_figs(fig_out,"fig3")

    plt.close()

def fig5():
    file_names =  ["T4-0_Lambda1-0_eps1_g0-1.csv","T4-0_Lambda10-0_eps1_g0-1.csv"]
    models = ["hard"] #"harmonic",
    methods = ["direct"]
    fig_out = plot_result(models,methods,file_names, ["equil","stiffness_control"],"constrained_kappa",adjust_subplot_fig5,make_legend_fig56)
    make_legend_fig56(fig_out)
    save_figs(fig_out,"fig5")
    plt.close()



def fig6():
    file_names =  ["T4-0_Lambda1-0_eps1_g0-1.csv","T4-0_Lambda10-0_eps1_g0-1.csv"]
    models = ["hard"] #"harmonic",
    methods = ["direct"]
    fig_out = plot_result(models,methods,file_names, ["equil","stiffness_control"],"negative_constrained_kappa_small",adjust_subplot_fig6,make_legend_fig56)
    make_legend_fig56(fig_out)
    save_figs(fig_out,"fig6")
    plt.close()

def fig7():
    file_names =  ["T3-0_Lambda1-4_eps1_g0-01.csv"]#,"T3-0_Lambda1-4_eps1_g0-01.csv"]
                   #"T7-0_Lambda1-4_eps1_g0-01.csv"]
    models = ["harmonic"] #"harmonic",
    methods = ["indirect","direct"]
    fig_out = plot_result(models,methods,file_names, ["noneq"],"none",adjust_subplot_fig7)
    make_legend(fig_out)

    save_figs(fig_out,"fig7")
    plt.close()


def fig8():
    file_names =  ["T7-0_Lambda1-4_eps1_g0-1.csv"]#,"T3-0_Lambda1-4_eps1_g0-01.csv"]#,"T3-0_Lambda1-4_eps1_g0-01.csv"]
                   #"T7-0_Lambda1-4_eps1_g0-01.csv"]
    models = ["harmonic"] #"harmonic",
    methods = ["indirect","direct"]
    fig_out = plot_result(models,methods,file_names, ["noneq"],"contract",adjust_subplot_fig8)
    make_legend(fig_out)
    save_figs(fig_out,"fig8")
    plt.close()

if __name__=="__main__":
    
    fig1()
    fig2()
    fig3()
    fig5()
    fig6()
    fig7()
    fig8()


