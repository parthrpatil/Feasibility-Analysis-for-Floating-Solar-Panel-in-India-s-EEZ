import numpy as np
import numpy.ma as ma
import pandas as pd
import matplotlib.pyplot as plt
from netCDF4 import Dataset ## pip install netCDF4
from mat4py import loadmat,savemat  ## pip install mat4py
import xlrd
import pickle
import scipy
import scipy.io as spio
import hdf5storage  ## pip install hdf5storage

#%%

# mat = spio.loadmat('E:\Work @ PDPU\Resource Data\Complementarity\ERA5_2001-2019_6hourly_0.5deg_India.mat')
# u = np.transpose(mat['u_ind'],(1,0,2))
# skt = np.transpose(mat['skt_ind'],(1,0,2))
# ssrd = np.transpose(mat['ssrd_ind'],(1,0,2))

#%%

# mat = hdf5storage.loadmat('D:\Work @ PDPU\Resource Data\Complementarity\ERA5_2001-2019_6hourly_0.125deg_India_02_u.mat')
# u = np.transpose(mat['u_ind'],(1,0,2))
# mat = hdf5storage.loadmat('D:\Work @ PDPU\Resource Data\Complementarity\ERA5_2001-2019_6hourly_0.125deg_India_02_skt.mat')
# skt = np.transpose(mat['skt_ind'],(1,0,2))
# mat = hdf5storage.loadmat('D:\Work @ PDPU\Resource Data\Complementarity\ERA5_2001-2019_6hourly_0.125deg_India_02_ssrd.mat')
# ssrd = np.transpose(mat['ssrd_ind'],(1,0,2))
