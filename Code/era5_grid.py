#!/usr/bin/env python

from pylab import *
import xarray as xr
import os,glob
from pyproj import Proj
import pandas as pd
import argparse
import numpy.ma as ma
import pyproj 
import ast # Safer than simple eval for extracting region codes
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
print("era5_grid.py",args)

datestr=args.date
hemis=args.hemisphere

yyyy,mm,dd=yyyymmdd(datestr)

hemis2={'Arc':'nh','Ant':'sh'}[hemis]

cs=12.5 
take_region=hemis

if take_region == 'Arc':
    pol=pyproj.Proj("EPSG:3413") # NSIDC Polar Stereographic EPSG 3413 for North
else:
    pol=pyproj.Proj("EPSG:3412") # NSIDC Polar Stereographic  EPSG 3412 for South                               
 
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
odir_tmp=prdir+'tmp/'
odir_grd=prdir+'grd/'
#!mkdir -p $odir_tmp $odir_grd
era5_daily_dir="/isibhv/projects/p_satpm/reanalysis/ERA5_OceanIce/"
fn1=glob.glob(era5_daily_dir+'/'+yyyy+'/era5_raw_'+yyyy+'-'+mm+'-'+dd+'_south.nc')
print(fn1)

xa_era5=xr.open_mfdataset(fn1)
era5_time=pd.to_datetime(array(xa_era5.time))
datestr=str(era5_time[0])[0:10]

eralon=array(xa_era5.longitude)
eralat=array(xa_era5.latitude)#[yhem:]

lon,lat=meshgrid(eralon,eralat)
xp,yp=mapll(lat.flatten(),lon.flatten())

tmpfile=odir_tmp+datestr+'_nn_grid.nc'
tabfile=odir_tmp+datestr+'_table.csv' 
outfile=odir_tmp+datestr+'_grd.nc'


for ke in xa_era5.keys():
    #print(ke)
    xvar=array(xa_era5[ke].mean(dim='time'))
    
    
    fvar=xvar.astype(float32).flatten()
    ind=isfinite(fvar) # Need to remove NaNs for gridding with surface?

    D={'x':xp[ind],'y':yp[ind],'z':fvar[ind]}

    df=pd.DataFrame(data=D)
    os.system('rm -f '+tabfile)
    os.system('rm -f '+tmpfile)

    df.to_csv(tabfile,header=False,index=False)
    cmd='gmt surface  '+tabfile+rx+' -I'+str(cs)+' -T0.0 -C0.1   -G'+tmpfile
    cmd='gmt nearneighbor  '+tabfile+rx+' -I'+str(cs)+'  -S30 -N4 -G'+tmpfile
    #print(cmd)
    os.system(cmd)
    os.system('rm -f '+outfile)
    cmd='gmt grdsample '+tmpfile+' -F -G'+outfile
    #print(cmd)
    os.system(cmd)

    xa=xr.open_dataarray(outfile)
    grd=array(xa)
    xa.close()

    grd1 = expand_dims(grd, axis=0)
    tmean=pd.to_datetime(array([datestr]))
    da1=xr.DataArray(grd1,coords={'x':XCS,'y':YCS,'time':tmean},dims=['time','y','x'],name=ke)
    da1.attrs=xa_era5[ke].attrs
    ds1=xr.Dataset({ke:da1})
    ofname=odir_grd+'Ant_ERA5_'+ke+'_'+datestr+'.nc'
    print('(Over)writing ',ofname)
    os.system('rm -f '+ofname)
    ds1.to_netcdf(ofname)
    del ds1

