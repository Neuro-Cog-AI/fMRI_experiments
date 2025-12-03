import os
import pandas as pd

# Define paths
output_dir = '../data/tsv_files/'

# Ensure output directory exists
os.makedirs(output_dir, exist_ok=True)
#

# Define a function to read and merge additional CSV files

        

def process_data(data):
    # Combine 'Structure' and 'Modality' into 'trial_type'
    data['trial_type'] = data['Structure'] + '_' + data['Modality'] + '_' + data['condition']
    
    # Convert 'TrialOnset_ms' to seconds and rename to 'onset'
    data['onset'] = data['TrialOnset_ms'] / 1000.0
    
    # Convert 'StimulusDuration_ms' to seconds and rename to 'duration'
    data['duration'] = data['StimulusDuration_ms'] / 1000.0
    
    # Rename 'RT_ms' to 'response_time'
    data['response_time'] = data['RT_ms']/1000.0
    return data
# Process each .xpd file in the input directory
old_col_names = ['subject_id','TrialNumber','TrialOnset_ms','Sentence','Structure','Modality','StimulusDuration_ms','KEY','RT_ms']
new_col_names = ['onset', 'duration', 'trial_type', 'response_time']

for subject_id in [1, 2]:
    session = 1
    task = 'MAIN'
    for run_id in range(1, 7):
        csv_dir = f"../data/data/subject_0{subject_id}/sub_0{subject_id}_run_{run_id}/"
        file_name = f"sub_0{subject_id}_run_{run_id}"
        csv_data = pd.read_csv(os.path.join(csv_dir, f"{file_name}.csv"))
        xpd_data = pd.read_csv(f"../data/data/{file_name}.xpd", delimiter=',', comment='#')  # Assuming tab-delimited .xpd files
        # Merge the dataframes on a common column, e.g., 'TrialNumber'
        merged_data = pd.concat([csv_data, xpd_data], axis=1)
    
        
        fn_base = f"sub-{subject_id:02d}_ses-{session}_task-{task}_run-{run_id:02d}_events"
        data = process_data(merged_data)
        data.to_csv(os.path.join(output_dir, f'{fn_base}.tsv'), sep='\t', index=False)
        