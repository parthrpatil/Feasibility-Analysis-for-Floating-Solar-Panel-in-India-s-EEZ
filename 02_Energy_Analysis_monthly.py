import numpy as np
import pandas as pd
import pickle
import matplotlib.pyplot as plt
from netCDF4 import Dataset ## pip install netCDF4
import mat4py  ## pip install mat4py
import scipy
import scipy.io as spio
import scipy.stats as st
import statsmodels.multivariate as sm
from sklearn.decomposition import PCA
from sklearn.cross_decomposition import CCA
from sklearn.cluster import KMeans
from sklearn import metrics 
from scipy.spatial.distance import cdist 

#%% Loading data from NetCDF file

ws = Dataset('E:\Work @ PDPU\Resource Data\ERA5_1979_2019_wind_skintemp_0.5deg.nc', mode='r')
t = ws.variables['time'][:]
lat = ws.variables['latitude'][:]
lon = ws.variables['longitude'][:]
u10 = ws.variables['u10_0001'][:]
v10 = ws.variables['v10_0001'][:]
skt = ws.variables['skt_0001'][:]
ssrd = ws.variables['ssrd_0001'][:]
ws.close()

#%% Wind energy analysis

U10 = np.sqrt(u10**2 + v10**2) # wind speed at 10 m height
a = 1/7 # Power law exponent
h = 105 # Hub height in m for Suzlon 2.8 MW turbine
U = (U10)*(h/10)**a # Extrapolation using Power law
U_mean = U.mean(0)

# Turbine power curve coefficents
Pwr = 2.8e6 # wind turbine rated power (W)
vin = 3 # cut-in speed (m/s)
vr = 9.5 # rated output speed (m/s)
vout = 20 #cut-out speed (m/s)

AT = 13070 #swept area of wind turbine in m^2 for Suzlon 2.8 MW turbine

Pw = np.zeros((491,68,66))

# Calculating power generation using power curve for Suzlon 2.8 MW turbine

for k in range(0,491):
    for i in range(0,68):
        for j in range(0,66):
            if (U[k,i,j] < 3):
                Pw[k,i,j] = 0;
            if (U[k,i,j] > 9.5):
                Pw[k,i,j] = 2.8e6;
            else:
                Pw[k,i,j] = -1340*(U[k,i,j]**4) + 25654*(U[k,i,j]**3) - 106535*(U[k,i,j]**2) + 143621*(U[k,i,j]) + 3.0

Pw_mean = Pw.mean(0)            

Cfw = Pw/Pwr #capacity factor of wind energy system
Cfw_mean = Cfw.mean(0)

#%% Solar energy analysis
 
Hs = ssrd/(24*3600) # surface incoming shortwave flux in W/m^2
Hs_mean = Hs.mean(0)
Ta = skt # surface skin temperature in K
Ta_mean = Ta.mean(0)
   
Apv = 16473 # area of PV pamel in m^2 (hasan et al. 2019)
Hstc = 1000 # solar irradiation at standard conditions i.e. 1000 W/m^2
Psr = 2.8e6 # rated power of PV panel = 2.8 MW
c1 = 0.93 # derating coefficient = 93%
c2 = (-0.005) # power temperature coefficient in -0.5 %/deg C
Tstc = 298 # temperatur at standard test condition in K

Ts_tetc = 320 # temp of PV panel at temp estimation test condition in K
Ta_tetc = 293 # ambient temp at temp estimation test condition in K
Htetc = 800 # solar irradiation at temp estimation test condition in W/m2

Ts = np.zeros((491,68,66))
Ps = np.zeros((491,68,66))
Cfs = np.zeros((491,68,66))
etas = np.zeros((491,68,66))

for k in range(0,491):
    for i in range(0,68):
        for j in range(0,66):
            Ts[k,i,j] = Ta[k,i,j] + Hs[k,i,j]*((Ts_tetc-Ta_tetc)/Htetc) # Temperature of PV panel in K
            Ps[k,i,j] = (Hs[k,i,j]/Hstc)*Psr*c1*(1+c2*(Ts[k,i,j]-Tstc)) # PV power output in W
            Cfs[k,i,j] = Ps[k,i,j]/Psr # capacity factor of solar energy system
            etas[k,i,j] = Ps[k,i,j]/(Hs[k,i,j]*Apv) # efficiency of solar energy system
    
skt_mean = skt.mean(0)
ssrd_mean = ssrd.mean(0)
Hs_mean = Hs.mean(0)
Ps_mean = Ps.mean(0)
Cfs_mean = Cfs.mean(0)
etas_mean = etas.mean(0)

#%% Saving Results

# dict1 = {"lat":lat, "lon":lon, "U":U,"Hs":Hs , "Ta":Ta, "Pw":Pw, "Ps":Ps, "Cfw":Cfw, "Cfs":Cfs}
# spio.savemat('E:\Work @ PDPU\Resource Data\Complementarity\Energy_Analysis_Results_monthly.mat',dict1)
