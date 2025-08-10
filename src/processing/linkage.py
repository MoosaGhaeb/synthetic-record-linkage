import pandas as pd
import jellyfish

def _calculate_match_score(record_a, record_b, weights):
    """Calculates a weighted Jaro-Winkler score between two records."""
    total_score = 0
    for field, weight in weights.items():
        score = jellyfish.jaro_winkler_similarity(str(record_a[field]), str(record_b[field]))
        total_score += score * weight
    return total_score

def link_datasets(df_a, df_b, weights, threshold):
    """Links two dataframes based on weighted similarity scores."""
    df_a['blocking_key'] = df_a['first_name'].str[0]
    df_b['blocking_key'] = df_b['first_name'].str[0]
    linked_records = []
    for index_a, record_a in df_a.iterrows():
        best_match_index_b = -1
        highest_score = 0
        blocking_key = record_a['blocking_key']
        if not blocking_key: continue
        candidate_pool = df_b[df_b['blocking_key'] == blocking_key]
        for index_b, record_b in candidate_pool.iterrows():
            score = _calculate_match_score(record_a, record_b, weights)
            if score > highest_score:
                highest_score, best_match_index_b = score, index_b
        if highest_score >= threshold:
            linked_records.append({
                'index_A': index_a,
                'index_B': best_match_index_b,
                'match_score': highest_score
            })
    return pd.DataFrame(linked_records)

def evaluate_results(linked_df, ground_truth_df):
    """Calculates and prints the precision and recall of the linkage."""
    if linked_df.empty:
        print("No links were made. Evaluation cannot proceed.")
        return

    linked_df['record_id_A'] = linked_df['index_A'].apply(lambda x: ground_truth_df.loc[x, 'record_id'])
    linked_df['record_id_B'] = linked_df['index_B'].apply(lambda x: ground_truth_df.loc[x, 'record_id'])
    
    true_positives = len(linked_df[linked_df['record_id_A'] == linked_df['record_id_B']])
    false_positives = len(linked_df) - true_positives
    total_possible_matches = len(ground_truth_df)
    false_negatives = total_possible_matches - true_positives

    precision = true_positives / (true_positives + false_positives) if (true_positives + false_positives) > 0 else 0
    recall = true_positives / (true_positives + false_negatives) if (true_positives + false_negatives) > 0 else 0
    f1_score = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0

    print("\n--- Evaluation Results ---")
    print(f"True Positives (Correct Links): {true_positives}")
    print(f"False Positives (Incorrect Links): {false_positives}")
    print(f"False Negatives (Missed Links): {false_negatives}")
    print("--------------------------")
    print(f"Precision: {precision:.2%}, Recall: {recall:.2%}, F1-Score: {f1_score:.2%}")
    print("--------------------------\n")