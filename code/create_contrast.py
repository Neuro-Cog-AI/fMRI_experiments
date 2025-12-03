import numpy as np
import json

import numpy as np
import json
import re # Import regex for advanced parsing

def get_factor_vectors():
    """
    Creates a contrast vector (n_contrasts-dim) based on a given contrast rule.
    It assigns 1s and -1s and then scales the values only if the vector
    does not sum to zero to ensure a zero sum.
    """
    
    factor_indices = {
    'audio': np.array([1,2,3,4,9,10,11,12,17,18])-1,
    'visual': np.array([5,6,7,8,13,14,15,16,19,20])-1,
    'obj': np.array(range(8)),
    'pp': np.array(range(8,20)),
    'lr': np.array(range(16)),
    'sr': np.array(range(16,20)),
    'GS': np.array([3,4,7,8,11,12,15,16,18,20])-1,
    'GD': np.array([1,2,5,6,9,10,13,14,16,18])-1,
    'LS': np.array([2,4,6,8,10,12,14,16])-1,
    'LD': np.array([1,3,5,7,9,11,13,15])-1
    }

    n_factors = np.concatenate(list(factor_indices.values())).max() + 1
    
    factor_vectors = {}
    for factor_name, indices in factor_indices.items():
        vector = np.zeros(n_factors, dtype=int)
        vector[indices] = 1
        factor_vectors[factor_name] = vector

    return factor_vectors


def create_contrast_vector(factor_vectors, contrast_rule):
    """
    Creates a contrast vector (n_contrasts-dim) based on a given contrast rule.
    It assigns 1s and -1s and then scales the values only if the vector
    does not sum to zero to ensure a zero sum.
    """
 

    parts = contrast_rule.split('>')
    first_side, second_side = parts[0].strip(), parts[1].strip()

    contrast_vector_sides = []
    for side in [first_side, second_side]:
        parts = side.split('|')
        main_part = parts[0].strip()
        filters = [f.strip() for f in parts[1:]]
        if '-' in main_part:
            pos_group, neg_group = main_part.split('-')
            pos_group = pos_group.strip()
            neg_group = neg_group.strip()
        else:
            pos_group = main_part.strip()
            neg_group = None

        n_factors = len(next(iter(factor_vectors.values())))
        filter_vec = np.ones(n_factors, dtype=int)
        for f in filters:
            filter_vec *= factor_vectors[f]
        
        if neg_group is None:
            contrast_vec = factor_vectors[pos_group] * filter_vec
        else:
            contrast_vec = (factor_vectors[pos_group] - factor_vectors[neg_group]) * filter_vec
        contrast_vec = contrast_vec/np.sum(np.abs(contrast_vec))
        contrast_vector_sides.append(contrast_vec)
    contrast_vec = contrast_vector_sides[0] - contrast_vector_sides[1]
        # pos_indices = sorted(list(set(group_indices.get(pos_group, [])).intersection(base_indices)))
        # neg_indices = sorted(list(set(group_indices.get(neg_group, [])).intersection(base_indices)))
        
        # for idx in pos_indices:
        #     vector[idx] = 1
        # for idx in neg_indices:
        #     vector[idx] = -1

        # if np.isclose(np.sum(vector), 0):
        #     return vector
        # else:
        #     n_pos = len(pos_indices)
        #     n_neg = len(neg_indices)
        #     if n_pos == 0 or n_neg == 0:
        #         raise ValueError("One or both groups are empty after filtering.")
            
        #     pos_weight = 1 / n_pos
        #     neg_weight = 1 / n_neg
            
        #     scaled_vector = np.zeros(n_contrasts)
        #     for idx in pos_indices:
        #         scaled_vector[idx] = pos_weight
        #     for idx in neg_indices:
        #         scaled_vector[idx] = -neg_weight
        
    return contrast_vec


def create_contrast_dict(contrast_rule, task="MAIN"):
    """
    Generates a dictionary for a contrast rule, including the weighted vector.

    Args:
        contrast_rule (str): The contrast rule, e.g., 'audio > visual'.
        task (str, optional): The name of the task. Defaults to "swp".

    Returns:
        dict: A dictionary containing the contrast definition.
    """

    factor_vectors = get_factor_vectors()
    try:
        weights_vector = create_contrast_vector(factor_vectors, contrast_rule)
    except ValueError as e:
        print(f"Skipping rule '{contrast_rule}' due to error: {e}")
        return {}
    
    # Use the contrast_rule directly as the dictionary key
    dict_key = contrast_rule
    
    # Set the name field to be the same as the contrast_rule
    name = contrast_rule
    
    
    contrast_dict = {
        dict_key: {
            "task": task,
            "name": name,
            "weights": weights_vector.tolist(),
            "description": None
        }
    }
    return contrast_dict

def generate_contrast_json_object(contrast_rules, task="MAIN"):
    """
    Generates a single Python dictionary from a list of contrast rules.
    """
    all_contrasts = {}
    for rule in contrast_rules:
        single_contrast = create_contrast_dict(rule, task)
        all_contrasts.update(single_contrast)
    return all_contrasts

# Define a list of example contrast rules
example_rules = [
    "GD - GS |audio|pp > lr - sr|audio|pp",
    "audio > visual"
]

# 1. Generate the Python dictionary
contrasts_data = generate_contrast_json_object(example_rules)

# 2. Save the dictionary as a JSON file, with a compact format for the weights
file_path = "contrasts.json"
with open(file_path, "w") as json_file:
    # Use json.dumps to get a string representation with custom formatting
    formatted_json_string = json.dumps(contrasts_data, indent=4)
    
    # Replace the default list formatting with a compact single-line version
    for key, value in contrasts_data.items():
        weights_list_str = str(value['weights']).replace(' ', '')
        formatted_json_string = formatted_json_string.replace(json.dumps(value['weights']), weights_list_str)

    json_file.write(formatted_json_string)

print(f"✅ Successfully saved {len(contrasts_data)} contrasts to '{file_path}'.")