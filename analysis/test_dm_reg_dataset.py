from datetime import date
from dm_reg_dataset import dataset

test_data = {
    # Correctly not expected in population
    # No practice registration 
    1: {
        "patients": {"date_of_birth": date(1950, 1, 1)},
        "practice_registrations": [{}],
        "clinical_events": [{}],
        "expected_in_population": False,
    },
    # QOF rule 1: diabetes resolved is after diabetes diagnosis date (expecting FALSE)
    2: {
        "patients": {"date_of_birth": date(1950, 1, 1)},
        "practice_registrations": [
            {
                "start_date": date(2010, 1, 1),
            },
        ],
        "clinical_events": [
            {
            "date": date(2020,1,1),
            "snomedct_code": "111552007",
            },
            {
            "date": date(2023,1,1),
            "snomedct_code": "315051004",
            },
        ],
        "expected_in_population": True,
        "expected_columns": {
            "age": 74,
            "dmlat_dat": date(2020,1,1),
            "dmres_dat": date(2023,1,1),
            "dm_reg_r1": False,
        },
    },
    # QOF rule 1: diabetes resolved is before diabetes diagnosis date (expecting TRUE)
    3: {
        "patients": {"date_of_birth": date(1950, 1, 1)},
        "practice_registrations": [
            {
                "start_date": date(2010, 1, 1),
            },
        ],
        "clinical_events": [
            {
            "date": date(2020,1,1),
            "snomedct_code": "111552007",
            },
            {
            "date": date(2015,1,1),
            "snomedct_code": "315051004",
            },
        ],
        "expected_in_population": True,
        "expected_columns": {
            "age": 74,
            "dmlat_dat": date(2020,1,1),
            "dmres_dat": date(2015,1,1),
            "dm_reg_r1": True,
        },
    },
    # QOF rule 1: diabetes resolved is missing (expecting TRUE)
    4: {
        "patients": {"date_of_birth": date(1950, 1, 1)},
        "practice_registrations": [
            {
                "start_date": date(2010, 1, 1),
            },
        ],
        "clinical_events": [
            {
            "date": date(2020,1,1),
            "snomedct_code": "111552007",
            },
        ],
        "expected_in_population": True,
        "expected_columns": {
            "age": 74,
            "dmlat_dat": date(2020,1,1),
            "dmres_dat": None,
            "dm_reg_r1": True,
        },
    },
    # QOF rule 2: patient is under 17 (expecting TRUE)
    5: {
        "patients": {"date_of_birth": date(2010, 1, 1)},
        "practice_registrations": [
            {
                "start_date": date(2010, 1, 1),
            },
        ],
        "clinical_events": [
            {
            "date": date(2020,1,1),
            "snomedct_code": "111552007",
            },
        ],
        "expected_in_population": True,
        "expected_columns": {
            "age": 14,
            "dmlat_dat": date(2020,1,1),
            "dmres_dat": None,
            "dm_reg_r1": True,
            "dm_reg_r2": True,
        },
    },
    # QOF combined: R1 TRUE, R2 TRUE, R should be FALSE
    6: {
        "patients": {"date_of_birth": date(2010, 1, 1)},
        "practice_registrations": [
            {
                "start_date": date(2010, 1, 1),
            },
        ],
        "clinical_events": [
            {
            "date": date(2020,1,1),
            "snomedct_code": "111552007",
            },
        ],
        "expected_in_population": True,
        "expected_columns": {
            "age": 14,
            "dmlat_dat": date(2020,1,1),
            "dmres_dat": None,
            "dm_reg_r1": True,
            "dm_reg_r2": True,
            "dm_reg": False,
        },
    },
    # QOF combined: R1 TRUE, R2 FALSE, R should be TRUE
    7: {
        "patients": {"date_of_birth": date(2000, 1, 1)},
        "practice_registrations": [
            {
                "start_date": date(2010, 1, 1),
            },
        ],
        "clinical_events": [
            {
            "date": date(2020,1,1),
            "snomedct_code": "111552007",
            },
        ],
        "expected_in_population": True,
        "expected_columns": {
            "age": 24,
            "dmlat_dat": date(2020,1,1),
            "dmres_dat": None,
            "dm_reg_r1": True,
            "dm_reg_r2": False,
            "dm_reg": True,
        },
 }
}