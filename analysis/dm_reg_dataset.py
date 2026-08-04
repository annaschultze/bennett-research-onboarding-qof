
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
# Define population  
#####################################################

dataset.define_population(has_registration)

