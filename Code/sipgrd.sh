#!/bin/bash

#SBATCH --partition=smp
#SBATCH --job-name=sip_daily
#SBATCH -N 1
#SBATCH --mem=500M
#SBATCH --mail-type=FAIL
#SBATCH --mail-user=lars.kaleschke@awi.de
#SBATCH --time=00:05:00
#SBATCH --qos=12h


echo JOB_ID: $SLURM_JOB_ID
echo JOB_NAME: $SLURM_JOB_NAME


cd /isibhv/projects/SEAICE/lkalesch/CleanCode/OceanIce/deliverable/Code
source /isibhv/projects/SMOS_ESL/miniconda_2022/etc/profile.d/conda.sh
source /isibhv/projects/SMOS_ESL/miniconda_2022/bin/activate cartopy

which python
python -V

srun python sip_grd_daily_era5_ifremer_asi.py --date $1
