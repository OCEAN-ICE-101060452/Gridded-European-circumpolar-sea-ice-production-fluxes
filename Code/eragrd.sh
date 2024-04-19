#!/bin/bash

#SBATCH --partition=smp
#SBATCH --job-name=era5grd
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

srun python era5_grid.py --date $1
