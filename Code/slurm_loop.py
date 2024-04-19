#!/usr/bin/env python
import pandas as pd
import os, os.path

# For parallel batch processing on HPC
# Needs to be run twice if some jobs fail

for date in pd.date_range('1992-01-01','2023-12-31'):
#for date in pd.date_range('1992-01-01','1992-01-10'):
    datestr=str(date)[0:10].replace('-','')
    testfile="/isibhv/projects/p_satpm/OceanIce/grd/Ant_ERA5_t2m_"+str(date)[0:10]+".nc"
    if not(os.path.exists(testfile)):
        print("not ",testfile)
        #os.system('sbatch eragrd.sh '+datestr)

#/isibhv/projects/p_satpm/OceanIce/sip/SIP_ASI_IFREMER_ERA5_12km_daily_'+datestr+'.nc'
for date in pd.date_range('1992-01-01','2023-12-31'):
#for date in pd.date_range('1992-01-01','1992-01-10'):
    datestr=str(date)[0:10].replace('-','')
    testfile='/isibhv/projects/p_satpm/OceanIce/sip/'+str(date)[0:4]+'/SIP_ASI_IFREMER_ERA5_12km_daily_'+datestr+'.nc'
    if not(os.path.exists(testfile)):
        print("not ",testfile)
        #print(datestr)
        #os.system('sbatch sipgrd.sh '+datestr)
