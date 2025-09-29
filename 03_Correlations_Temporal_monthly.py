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

#%% Data loading

mat = spio.loadmat('E:\Work @ PDPU\Resource Data\Complementarity\Energy_Analysis_Results_monthly.mat')

x = mat['Cfw']
y = mat['Cfs']

#%% Temporal Correlation (Simple i.e. Pearson)
r = np.zeros((68,66))

for l in range(0,68):
    for m in range(0,66):
        r[l,m] = np.corrcoef(x[:,l,m], y[:,l,m])[0,1]  # Pearson correlation
         
#%% Temporal Correlation (Multiple correlations) (SciPy Correlation Calculation)
print('SciPy Correlation')

# rp = np.zeros((68,66))
# pp = np.zeros((68,66))
rs = np.zeros((68,66))
rk = np.zeros((68,66))

for l in range(0,68):
    for m in range(0,66):
        # rp[l,m], pp[l,m] = st.pearsonr(x[:,l,m], y[:,l,m])  # Pearson correlation
        rs[l,m] = st.spearmanr(x[:,l,m], y[:,l,m]).correlation  # Spearman correlation
        rk[l,m] = st.kendalltau(x[:,l,m], y[:,l,m]).correlation  # Kendall correlation 
        
#%% Temporal Correlation (Canonical Correlation Analysis)
print('Canonical Correlation')

rp_cca = np.zeros((68,66))
rs_cca = np.zeros((68,66))
rk_cca = np.zeros((68,66))
pp_cca = np.zeros((68,66))
ps_cca = np.zeros((68,66))
pk_cca = np.zeros((68,66))

cca = CCA(n_components=1)

for l in range(0,68):
    for m in range(0,66):
        cca.fit(x[:,l,m].reshape(-1,1), y[:,l,m])
        x_c, y_c = cca.transform(x[:,l,m].reshape(-1,1), y[:,l,m])
        rp_cca[l,m], pp_cca[l,m] = st.pearsonr(x_c.reshape(-1,),y_c)  # Prearson correlation
        rs_cca[l,m], ps_cca[l,m] = st.spearmanr(x_c.reshape(-1,),y_c)  # Spearman correlation
        rk_cca[l,m], pk_cca[l,m] = st.kendalltau(x_c.reshape(-1,),y_c)  # Kendall correlation 
        
# %varexp --imshow rp_cca
# %varexp --imshow rs_cca
# %varexp --imshow rk_cca

#%% Saving Results

# dict1 = {"rk":rk, "rp":rp, "rs":rs, "rk_cca":rk_cca, "rp_cca":rp_cca, "rs_cca":rs_cca}

# spio.savemat('E:\Work @ PDPU\Resource Data\Complementarity\Correlation_Temporal_Results_monthly.mat',dict1)

#%%

