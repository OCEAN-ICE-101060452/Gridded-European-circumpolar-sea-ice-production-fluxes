#!/usr/bin/env python

from pylab import *
import xarray as xr
import os,glob
from pyproj import Proj
import scipy.ndimage as ndi
import pandas as pd
import argparse
import numpy.ma as ma
import warnings
warnings.filterwarnings(action='ignore', message='All-NaN slice encountered')

def date_str2(date):
    return str(pd.to_datetime(date)).replace('-','').replace(' ','')[0:10]

def yyyymmdd(date):
    datestr=date_str2(date)
    yyyy,mm,dd=datestr[0:4],datestr[4:6],datestr[6:8]
    return yyyy,mm,dd
#import scipy.ndimage.filters as filt
#warnings.simplefilter('ignore')

                                                                  
parser = argparse.ArgumentParser()
parser.add_argument("--hemisphere", default="Ant", help="Hemisphere Arc or Ant")
parser.add_argument("--date", default="today", help="process date. ")
                   
parser.parse_args()
args = parser.parse_args()
print("sip_grd_daily_era5_ifremer_asi.py",args)

datestr=args.date
hemis=args.hemisphere

yyyy,mm,dd=yyyymmdd(datestr)

hemis2={'Arc':'nh','Ant':'sh'}[hemis]

cs=12.5 
take_region=hemis

if take_region == 'Arc':
    pol=Proj("EPSG:3413") # NSIDC Polar Stereographic EPSG 3413 for North
else:
    pol=Proj("EPSG:3412") # NSIDC Polar Stereographic  EPSG 3412 for South                               
 
def mapxy(x,y):
    lon,lat=pol(x*1000,y*1000, inverse=True) 
    return lat,lon

def mapll(lat,lon): 
    x,y=pol(lon,lat, inverse=False) 
    return x/1000,y/1000

def def_regions(): 
    regions={}
    regions.update({'Arc': [1,3750.0,5850.0,-3850.0,-5350.0]}) 
    regions.update({'Ant': [-1,3950.0,4350.0,-3950.0,-3950.0]}) 
    return regions

def region_corners(take_region):
    regions=def_regions()
    sgn,cds= regions[take_region][0],regions[take_region][1:5]
    x0,y0,x2,y2=cds[0],cds[1],cds[2],cds[3]
    corners=[x0,y0,x2,y2,sgn]
    return corners

def Freezing_rate(T_a,V_a):
    """Eq. (9) of Pease (1987)
    Input T_a: air temperature in deg C
    Input V_a: wind speed in m/s
    """
    return -1.0/(rho_i*L)*(sig*ema*T_a**4.0-Q_lu+rho_a*C_h*C_p*V_a*(T_a-T_w))

# Constants
sig=5.67e-8 # W/mK**4 Boltzmann
e_w=0.98 # Water thermal emissivity
T_abs=273.16 # K
L=3.34e5 # J/kg Latent heat of fusion
T_w=T_abs-1.8 # Water temperature
rho_i=950.0 # kg/m**3 young ice density
rho_a=001.3 # kg/m**3 cold air density
ema=0.95 # Effective emissivity of atmosphere
C_h=2e-3 # sensible heat coefficient
C_p=1004.0 # J/deg kg specific heat of air
Q_lu=sig*e_w*T_w**4 # Longwave upwelling radiation W/m**2

x0,y0,x2,y2,sgn=region_corners(take_region)
rx=' -R'+str(x2)+'/'+str(x0)+'/'+str(y2)+'/'+str(y0)
#print(take_region,cs,rx)
#lon,lat=meshgrid(eralon,eralat)
#xp,yp=mapll(lat.flatten(),lon.flatten())

#y=linspace(y2+cs/2,y0-cs/2,int((y0-y2)/cs))
#x=linspace(x2+cs/2,x0-cs/2,int((x0-x2)/cs))
XCS=np.linspace(x2,x0,int((x0-x2)/cs)) # X,Y coordinates
YCS=np.linspace(y2,y0,int((y0-y2)/cs))

#######


prdir='/isibhv/projects/p_satpm/OceanIce/'
sip_grd=prdir+'sip/'+yyyy+'/'
os.system('mkdir -p '+sip_grd) 
odir_tmp=prdir+'tmp/'
odir_grd=prdir+'grd/'
#!mkdir -p $odir_tmp $odir_grd

sic_thresh=0.7 # To clip ocean
sipname='sea_ice_production'


yyyy,mm,dd=yyyymmdd(datestr)
ifremer_asi_dir='/isibhv/projects/p_satpm/products/sea_ice_concentration/IFREMER/south/'
ifremer_asi_fn=ifremer_asi_dir+yyyy+'/'+datestr+'.nc'
xa_asi=xr.open_dataset(ifremer_asi_fn)
sic=flipud(ma.masked_invalid(xa_asi.concentration[0,:,:]))
sicma15=sic<sic_thresh # Generate surrounding open water mask 
sicma15lab,nlab=ndi.label(sicma15)
surround_water=sicma15lab==1 # Need to be checked

pat=odir_grd+'Ant_ERA5_*_'+yyyy+'-'+mm+'-'+dd+'.nc'
#print(pat)
fneragrd=glob.glob(pat)
#fneragrd
xa_era5=xr.open_mfdataset(fneragrd)

t2m=ma.masked_invalid(xa_era5.t2m[0,:,:])
u10=ma.masked_invalid(xa_era5.u10[0,:,:])
v10=ma.masked_invalid(xa_era5.v10[0,:,:])
wv=sqrt(u10**2+v10**2)

FR=Freezing_rate(t2m,wv)*60*60*24 # Freezing rate in m/day
ice_production=ma.array((1-sic/100.0)*FR)
ice_production[surround_water]=0

grd1 = expand_dims(ice_production, axis=0)
tmean=array([pd.to_datetime(datestr)])
da1=xr.DataArray(grd1,coords={'x':XCS,'y':YCS,'time':tmean},dims=['time','y','x'],name=sipname)
da1.attrs['standard_name']=sipname
da1.attrs['units']='m/day'
ds1=xr.Dataset({sipname:da1})
ofname=sip_grd+'SIP_ASI_IFREMER_ERA5_12km_daily_'+datestr+'.nc'
print('(Over)writing ',ofname)
os.system('rm -f '+ofname)
ds1.to_netcdf(ofname)
del ds1