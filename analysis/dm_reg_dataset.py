
from ehrql import create_dataset, show

from ehrql.tables.tpp import (
    patients, 
    practice_registrations, 
    clinical_events
)

import codelists

#####################################################
# Initialise dataset 
#####################################################

dataset = create_dataset()

# dummy data configuration
dataset.configure_dummy_data(population_size=50)

#####################################################
# Define variables 
#####################################################

#ADMINISTRATIVE
index_date = "2024-03-31"
has_registration = practice_registrations.for_patient_on(index_date).exists_for_patient()

#DEMOGRAPHICS
dataset.age = patients.age_on(index_date)

# DMLAT_DAT: Date of the most recent diabetes diagnosis up to and
# including the achievement date.

dataset.dmlat_dat = (
    clinical_events.where(clinical_events.snomedct_code.is_in(codelists.dm_cod))
    .where(clinical_events.date.is_on_or_before(index_date))
    .sort_by(clinical_events.date)
    .last_for_patient()
    .date
)

# DMRES_DAT: Date of the most recent diabetes diagnosis up to and
# including the achievement date.

dataset.dmres_dat = (
    clinical_events.where(clinical_events.snomedct_code.is_in(codelists.dmres_cod))
    .where(clinical_events.date.is_on_or_before(index_date))
    .sort_by(clinical_events.date)
    .last_for_patient()
    .date
)

#####################################################
# Define QOF Rules   
#####################################################

# DM REGISTER (DM_REG)
# DM_REG rule 1:
# Pass to the next rule all patients from the specified population who meet
# both of the criteria below:  Have a diabetes diagnosis in the patient record
# up to and including the achievement date. Latest diabetes diagnosis is not
# followed by a diabetes resolved code.
dataset.dm_reg_r1 = (dataset.dmres_dat < dataset.dmlat_dat) | (dataset.dmlat_dat.is_not_null() & dataset.dmres_dat.is_null())

# DM_REG rule 2:
# Reject patients passed to this rule who 
# are aged under 17 years old on the achievement date. 
# Select the remaining patients.
dataset.dm_reg_r2 = dataset.age < 17

dataset.dm_reg = (dataset.dm_reg_r1) & ~(dataset.dm_reg_r2)

#####################################################
# Define population  
#####################################################

dataset.define_population(has_registration)

