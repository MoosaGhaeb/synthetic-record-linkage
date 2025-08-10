import random

def _add_typo(text):
    if not text: return text
    pos = random.randint(0, len(text) - 1)
    action = random.choice(['insert', 'delete', 'substitute'])
    char = random.choice('abcdefghijklmnopqrstuvwxyz')
    if action == 'delete': return text[:pos] + text[pos+1:]
    if action == 'insert': return text[:pos] + char + text[pos:]
    if action == 'substitute': return text[:pos] + char + text[pos+1:]

def _swap_names(record):
    record['first_name'], record['last_name'] = record['last_name'], record['first_name']
    return record

def _change_date_format(date_str):
    try:
        parts = date_str.split('-')
        return f"{parts[2]}/{parts[1]}/{parts[0]}"
    except (IndexError, AttributeError): return date_str

def _change_phone_format(phone_str):
    if not phone_str: return phone_str
    errors = [
        lambda s: '+46' + s[1:].replace('-', '').replace(' ', ''),
        lambda s: '+460' + s[1:].replace('-', '').replace(' ', ''),
        lambda s: s[1:],
        lambda s: s.replace('-', '')
    ]
    return random.choice(errors)(phone_str)

def _abbreviate_street(address):
    return address.replace('vägen', 'v.').replace('gatan', 'g.')

def corrupt_dataframe(df, probability):
    """Applies various corruptions to a DataFrame probabilistically."""
    corrupted_df = df.copy()
    for index, row in corrupted_df.iterrows():
        if random.random() < (probability / 2): row = _swap_names(row)
        for field in ['first_name', 'last_name', 'street_address', 'city', 'email']:
            if random.random() < probability: row[field] = _add_typo(str(row[field]))
        if random.random() < probability: row['date_of_birth'] = _change_date_format(row['date_of_birth'])
        if random.random() < probability: row['phone_number'] = _change_phone_format(row['phone_number'])
        if random.random() < probability: row['street_address'] = _abbreviate_street(row['street_address'])
        if random.random() < (probability / 2): row[random.choice(['email', 'phone_number'])] = None
        corrupted_df.loc[index] = row
    return corrupted_df