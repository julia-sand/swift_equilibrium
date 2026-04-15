import matplotlib.pyplot as plt 
import numpy as np 

from plotscript import PlotParams,save_figs,make_legend

def plot_result(models,methods,file_names,equil,constrained_kappa,
                adjust_subplot=None):
    
    plotter = PlotParams("swiftequilibration")

    #uncomment if you want the label
    #param_label = plotter.make_paramlabel(file_name)
    
    fig_out = plotter.make_fig()
    gs_cumulants = plotter.make_gridspec(fig_out)
    plot_all_cumulants(plotter,fig_out,gs_cumulants,
                                    models,
                                    methods,
                                    file_names,
                                    equil=equil,constrained_kappa=constrained_kappa)

    if adjust_subplot is not None:
        adjust_subplot(gs_cumulants)
    else: 
        plt.tight_layout()
    
    return fig_out


def plot_first_order_result(file_names,equil,
                adjust_subplot=None):
    
    plotter = PlotParams("experimental")

    #uncomment if you want the label
    #param_label = plotter.make_paramlabel(file_name)
    
    fig_out = plotter.make_fig()
    gs_cumulants = plotter.make_gridspec(fig_out)
    plot_first_order_cumulants(plotter,fig_out,gs_cumulants,
                                    file_names,
                                    equil=equil)

    if adjust_subplot is not None:
        adjust_subplot(gs_cumulants)
    #else: 
    #    plt.tight_layout()
    
    return fig_out

def plot_all_cumulants(plotter,fig,gs_cumulants,models,methods,file_names,equil,constrained_kappa):
    """
    Plots the data of specified parameters (via the filename) and returns matplotlib figure.
    """

    label_ind = 1
    c_ind = 1
    xmax = 0

    for eq in equil:
        for file_name in file_names:
            
            param_label = plotter.make_paramlabel(file_name)
            #pdb.set_trace()
            for model_type in models:
                for method in methods:
                    #legendlabel=f"{model_type}, {method}"

                    try:   
                        df = plotter.get_data(model_type,method,eq,file_name,constrained_kappa)

                        #use stiffness as a control in the plot for all values
                        if "stiffness_control" in equil:
                            eq_temp = "stiffness_control"
                            filter_delta=50
                            label_ind += 1
                        else:
                            eq_temp = eq
                            filter_delta=None
                        if "slowfast" in methods:
                            c_temp = "slowfast"
                        else:
                            c_temp = "0"
                

                        plot_params_all = dict(tseries= df.t.to_numpy(),
                                                model_type=model_type,
                                                method=method,
                                                paramlabel= param_label,
                                                equil=eq,
                                                file_name=file_name)

                        ax =plt.subplot(gs_cumulants[0, 2:4]) if eq_temp!="stiffness_control" else plt.subplot(gs_cumulants[0,3:])
                        plotter.format_subplot(ax,df.x1.to_numpy(),label_ind,c_ind,filter_delta,**plot_params_all)
                        ax=plt.subplot(gs_cumulants[0, 0:2]) if eq_temp!="stiffness_control" else plt.subplot(gs_cumulants[0,:3])
                        plotter.format_subplot(ax,df.x3.to_numpy(),label_ind,c_ind,filter_delta,**plot_params_all)
                        ax=plt.subplot(gs_cumulants[0, 4:]) if eq_temp!="stiffness_control" else plt.subplot(gs_cumulants[1,:3])
                        plotter.format_subplot(ax,df.x2.to_numpy(),label_ind,c_ind,filter_delta,**plot_params_all)
                        ax=plt.subplot(gs_cumulants[1,:3]) if eq_temp!="stiffness_control" else plt.subplot(gs_cumulants[1,3:])
                        plotter.format_subplot(ax,df.kappa.to_numpy(),label_ind,c_ind,filter_delta,**plot_params_all)
                        
                        
                        if (method =="direct" or (model_type=="control" and eq==False)):
                            lambda_series = np.gradient(df["kappa"].to_numpy(),df.t.to_numpy())
                        
                        elif method =="slowfast":
                        
                            lambda_series = plotter.get_slowfast_y4(df,plotter.get_g(file_name))
                        
                        else:
                        
                            lambda_series = plotter.b(df.y4,model_type,plotter.get_Lambda(file_name),plotter.get_g(file_name))

                        ax = plt.subplot(gs_cumulants[1, 3:]) if eq_temp!="stiffness_control" else None                                      
                        plotter.format_subplot(ax,lambda_series,label_ind,c_ind,filter_delta,**plot_params_all)
                        
                        #c_ind += 1
                        if method =="slowfast":
                            c_ind += 1
                        
                        #get max time for x axis adjusting
                        xmax = np.maximum(xmax, df.t.max())

                    except FileNotFoundError:
                        pass
                                            
    plt.subplots_adjust(wspace=0.5)
    xloc = 0.02 if eq_temp!="stiffness_control" else (2/3)*0.02
    yloc= 0.88
                                                
    if eq_temp!="stiffness_control":
        plotter.add_labels(plt.subplot(gs_cumulants[0,0:2]),xmax,"(a)",xloc,yloc,r"Mom. Variance, $\mathscr{x}^{(3)}_t$") #mom variance 
        plotter.add_labels(plt.subplot(gs_cumulants[0,2:4]),xmax,"(b)",xloc,yloc,r"Position Variance, $\mathscr{x}^{(1)}_t$") #pos variance
        plotter.add_labels(plt.subplot(gs_cumulants[0,4:]),xmax,"(c)",xloc,yloc,r"Cross Correlation, ${\mathscr{x}}^{(2)}_t$") #x correlation
        plotter.add_labels(plt.subplot(gs_cumulants[1,:3]),xmax,"(d)",xloc*(2/3),yloc,r"Stiffness, $\mathscr{k}_t$") #stiffness
        plotter.add_labels(plt.subplot(gs_cumulants[1,3:]),xmax,"(e)",xloc*(2/3),yloc,r"Control, $\lambda_t$") #control , lambda
    else: 
        plotter.add_labels(plt.subplot(gs_cumulants[0,:3]),xmax,"(a)",xloc*(2/3),yloc,r"Mom. Variance, $\mathscr{x}^{(3)}_t$") #mom variance
        plotter.add_labels(plt.subplot(gs_cumulants[0,3:]),xmax,"(b)",xloc*(2/3),yloc,r"Position Variance, $\mathscr{x}^{(1)}_t$") #pos variance
        plotter.add_labels(plt.subplot(gs_cumulants[1,:3]),xmax,"(c)",xloc*(2/3),yloc,r"Cross Correlation, $\mathscr{x}^{(2)}_t$") #x correlation
        plotter.add_labels(plt.subplot(gs_cumulants[1,3:]),xmax,"(d)",xloc*(2/3),yloc,r"Stiffness, $\mathscr{k}_t$") #stiffness

    return fig

def plot_first_order_cumulants(plotter,fig,gs_cumulants,file_names,equil):
    """
    Plots the data of specified parameters (via the filename) and returns matplotlib figure.
    model is hard 
    method is direct only. 
    """

    xmax = 0

    for eq in equil:
        for file_name in file_names:
            
            param_label = plotter.make_paramlabel(file_name)

            df = plotter.get_data("hard","direct",eq,file_name,"none")
            
            eq_temp = eq
            
            filter_delta=None
            
            c_temp = "0"
    
            plot_params_all = dict(tseries= df.t.to_numpy(),
                                    model_type="hard",
                                    method="direct",
                                    paramlabel= param_label,
                                    equil=eq,
                                    file_name=file_name)

            #get max time for x axis adjusting
            xmax = np.maximum(xmax, df.t.max())

            ax = plt.subplot(gs_cumulants[:, :2])
            plotter.format_subplot(ax,df.mu1.to_numpy(),1,1,None,**plot_params_all)
            ax=plt.subplot(gs_cumulants[:, 2:4])
            plotter.format_subplot(ax,df.mu2.to_numpy(),1,1,None,**plot_params_all)
            ax=plt.subplot(gs_cumulants[:, 4:])
            plotter.format_subplot(ax,df.mu3.to_numpy(),1,1,None,**plot_params_all)
    
    xloc = 0.02
    yloc= 0.88

    plotter.add_labels(plt.subplot(gs_cumulants[:,:2]),xmax,"(a)",xloc,yloc,r"Position Mean, $\mu^{(1)}_t$") 
    plotter.add_labels(plt.subplot(gs_cumulants[:,2:4]),xmax,"(b)",xloc,yloc,r"Momentum Mean, $\mu^{(2)}_t$") #pos variance
    plotter.add_labels(plt.subplot(gs_cumulants[:,4:]),xmax,"(c)",xloc,yloc,r"Trap Center, $\mu^{(3)}_t$") #x correlation
   
    return

def test_fig_first_order_cumulants():
    file_names =  ["T50_Lambda2_alpha10_Q5_.csv"]#,"T3-0_Lambda1-4_eps1_g0-01.csv"]
                   
    fig_out = plot_first_order_result(file_names, ["equil","noneq"])
    save_figs(fig_out,"test_fig_40")
    make_legend(fig_out)
    plt.close()

if __name__=="__main__":

    test_fig_first_order_cumulants()