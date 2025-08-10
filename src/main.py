import pandas as pd
import os
import copy

import config
from processing.generation import generate_ground_truth_data
from processing.corruption import corrupt_dataframe
from processing.linkage import link_datasets, evaluate_results

def main():
    """Runs the entire data generation and record linkage pipeline."""
    
    os.makedirs(config.OUTPUT_DIR, exist_ok=True)
    ground_truth_df = generate_ground_truth_data(config.NUM_RECORDS, config.LOCALE)
    ground_truth_df.to_csv(config.GROUND_TRUTH_FILE, index=False)
    print(f"Ground truth data saved to '{config.GROUND_TRUTH_FILE}'")

    print("\nCorrupting datasets...")
    df_a = corrupt_dataframe(copy.deepcopy(ground_truth_df), config.CORRUPTION_PROBABILITY)
    df_b = corrupt_dataframe(copy.deepcopy(ground_truth_df), config.CORRUPTION_PROBABILITY)
    
    df_a.drop(columns=['record_id']).to_csv(config.DATASET_A_FILE, index=False)
    df_b.drop(columns=['record_id']).to_csv(config.DATASET_B_FILE, index=False)
    print(f"Corrupted datasets saved.")

    print("\nLinking records...")
    df_a_to_link = pd.read_csv(config.DATASET_A_FILE).fillna('')
    df_b_to_link = pd.read_csv(config.DATASET_B_FILE).fillna('')
    
    linked_results_df = link_datasets(
        df_a_to_link, df_b_to_link, config.LINKAGE_WEIGHTS, config.MATCH_THRESHOLD
    )
    linked_results_df.to_csv(config.LINKED_RESULTS_FILE, index=False)
    print(f"Matching complete. {len(linked_results_df)} links found.")
    
    evaluate_results(linked_results_df, ground_truth_df)

    print("Pipeline finished successfully! ✨")


if __name__ == "__main__":
    main()