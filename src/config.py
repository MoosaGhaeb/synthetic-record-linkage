import os

OUTPUT_DIR = 'data'
GROUND_TRUTH_FILE = os.path.join(OUTPUT_DIR, 'ground_truth.csv')
DATASET_A_FILE = os.path.join(OUTPUT_DIR, 'dataset_A.csv')
DATASET_B_FILE = os.path.join(OUTPUT_DIR, 'dataset_B.csv')
LINKED_RESULTS_FILE = os.path.join(OUTPUT_DIR, 'linked_results.csv')

NUM_RECORDS = 1000
LOCALE = 'sv_SE'

CORRUPTION_PROBABILITY = 0.15

MATCH_THRESHOLD = 0.8
LINKAGE_WEIGHTS = {
    'first_name': 0.4,
    'last_name': 0.4,
    'street_address': 0.2
}
