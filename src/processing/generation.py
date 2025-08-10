import pandas as pd
from faker import Faker

def _generate_clean_phone_number(fake):
    """Generates a phone number in a consistent format."""
    return fake.numerify(text='07#-### ## ##')

def generate_ground_truth_data(num_records, locale):
    """Generates a Pandas DataFrame with synthetic 'ground truth' data."""
    print(f"Generating {num_records} records for locale '{locale}'...")
    fake = Faker(locale)
    records = []
    for i in range(num_records):
        records.append({
            'record_id': 1001 + i,
            'first_name': fake.first_name().lower(),
            'last_name': fake.last_name().lower(),
            'date_of_birth': fake.date_of_birth(minimum_age=18, maximum_age=85).strftime('%Y-%m-%d'),
            'street_address': fake.street_address().lower(),
            'city': fake.city().lower(),
            'email': fake.email().lower(),
            'phone_number': _generate_clean_phone_number(fake)
        })
    print("Data generation complete.")
    return pd.DataFrame(records)