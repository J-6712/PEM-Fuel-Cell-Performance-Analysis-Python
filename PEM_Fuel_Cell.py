import numpy as np
import matplotlib.pyplot as plt

# Current density range
i = np.linspace(0.1, 1.95, 150)

# PEM parameters
E = 1.0          # Open circuit voltage (V)
A = 0.06         # Activation constant
R = 0.2          # Ohmic resistance
B = 0.03         # Concentration constant
i_max = 2.0      # Maximum current density


#------------------
# activation losses (eta_act)
#------------------

r = 8.314        # Gas Constant
F = 96485.3321   # Faraday constatnt
alpha = 0.5      # Charge transfer co-efficient
n = 2            # Number  of electron per reaction step
i0 = 0.01        # exchange current density, which is assumed constant 

T_range = [333.15, 343.15, 353.15]
for T in T_range:

    """T = float(input("Temperatute: ", "K"))"""


    eta_act = (r * T) / (alpha * n * F) * np.log(i / i0)


    #-----------------------
    # Ohmic losses (eta_ohm)
    #-----------------------

    '''Ii can be find by eqution,  

    eta_ohm = i * R (internal resistence)
            = i * (R_elec + R_conta + (t_mem/sigma_mem))'''   

    
    R_elec = 0.002         # unit - ohm cm² - ( electronic resistence)
    R_contact = 0.003      # unit - ohm cm² - ( Contact resistence)
    t_mem = 0.01           # unit - cm      - ( Menbrane thickness )

    sigma_0 = 0.1         # refernce conductivity based on literature value
    a = 0.02               # Temperature sensitivity co-efficient bsed on literature value
    T_ref = 353.15            #  PEM Fuel cell norally operated at tmperature 80° c or 353 


    sigma_mem = sigma_0 * np.exp(a * (T - T_ref))

    eta_ohm = i * (R_elec + R_contact + (t_mem/sigma_mem))

    
    #-------------------------------
    # Concentration Losses (eta_conc)
    #-------------------------------

    r = 8.314            # Gas constant, which already written in 18th line
    F = 96485.3321       # Feraday constant also written in line 19th 
    n_conc = 4           # Number of electronn transfer per molecular reactent( H2 = 4, O2 = 2)
    i_L = 2.0            # Limitting current density (A.m6-2)

    # i_l = (n * F * D_eff * CB)/ delta 

    eta_conc = ((r * T)/(n_conc * F)) * np.log(i_L / (i_L - i))
    
    P_range = [1, 2, 3]        # Pressure range from  to 3 atm
    for Pressure in P_range:
        P_H2 = Pressure             # atm, it is hydrogen pressure
        P_O2 = Pressure             # atm, it is oxygen pressure

        E_nernst = 1.229 - 0.85e-3 * (T - 298.15) + ((r * T)/(2 * F)) * np.log(P_H2 * np.sqrt(P_O2))


        #----------------------
        # PEM Fuel Cell VOltage
        #----------------------

        V = E_nernst - eta_act - eta_ohm - eta_conc

        # Polarization Curve
        plt.figure(1, figsize=(8,6))
        plt.plot(i, V,
                linewidth=1.5,
                label = f"T = {T:.0f} K, P = {Pressure} atm")
    

        #-----------------
        # Power Density 
        #----------------
 
        P = V * i                    # jule / Amp
    
        print("Acct losses: ", eta_act)
        print("Ohmic Losses: ", eta_ohm)
        print("COncentration Losses", eta_conc)
        print("Cell Voltage", V)
        print("Power Density", P)

        P_max = np.max(P)             # Find Maximum Power 

        index_max = np.argmax(P)      # Find Positin of Maximum Power, by Example: P = [0.1, 0.2, 0.8, 0.7] than maximum = 0.8 

        i_opt = i[index_max]          # Find corresponding Current Density
        

        # Power Cuve 
        plt.figure(2, figsize=(8,6))
        plt.plot(i, P,
                linewidth=1.5,
                label = f"T = {T:.0f} K, P = {Pressure} atm")
        
        # optimum point 
        plt.scatter(i_opt, P_max,
                    s = 10,           
                    marker='^')     # Plot the Optimum Point, where s= 10 for point size, marker  ="^" for Triangel point 
         
        
        """
        # text lable                # Text  lable is used for showing value on the grapg at perticula point, here it used for idicat optimum current density and maximum  power and  on graph 
        plt.text(i_opt, P_max,
                 f"Max Power\n({i_opt:.2f}, {P_max:.2f})") """     # wher \n indicate move to the new line &  (:.2f) = decimal places 1.5468 = 1.54   

        print(f"Maximum Power = {P_max:.3f} w/cm²")
        print(f"Optimum Current Density = {i_opt:.3f} A/cm² ")




        #------------------------------
        # Voltage Efficiency (n_eff)
        #------------------------------
        
        # equation:  n_eff = (V_cell/ 1.299 or 1.48 or 1.25 ) x 100
        '''HHV = 1.48, 
           LHv = 1.2
           Revrsible PEM Voltage = 1.229
           
           So here we use Reversible PEM voltage(1.229) because HHV & LHV based on thermal voltage '''

        V_efficiency = (V/1.229)*100

        # Efficiency Curve
        plt.figure(3, figsize=(8,6))
        plt.plot(i, V_efficiency,
                linewidth= 1.5,
                label = f"T = {T:.0f}K, P = {Pressure}atm")
        

# polarization curve formating
plt.figure(1)
plt.xlabel("Current Density (A/cm²)", fontsize=12)
plt.ylabel("Cell Voltage (V)", fontsize=12)
plt.title("PEM Fuel Cell Polarization Curve", fontsize=12)
plt.legend(fontsize=10)
plt.grid(True, linestyle='--', alpha=0.6)

# Power Curve Formating
plt.figure(2)
plt.xlabel("Current Density (A/cm²)", fontsize=12)
plt.ylabel("Power Density (W/cm²)", fontsize=12)
plt.title("PEM Fuel Cell Power Curve", fontsize=12)
plt.legend(fontsize=10)
plt.grid(True, linestyle='--', alpha=0.6)

# Efficiency curve
plt.figure(3)
plt.xlabel("Current Density (A/cm²)", fontsize=12)
plt.ylabel("Efficiency (%)", fontsize=12)
plt.title("PEM Fuel Cell Voltage Efficiency", fontsize=12)
plt.legend(fontsize=10)
plt.grid(True, linestyle='--', alpha=0.6)

plt.show()

