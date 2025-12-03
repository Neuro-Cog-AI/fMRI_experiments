#!/bin/bash
i
# A script to run fMRI analyses with different contrast sets.
# Usage: ./run_analysis.sh [option]
# Options:
#   --all  - runs all combinations of contrasts
#   --main - runs only the main contrasts

# --- Define Contrast Lists ---

# List for main contrasts only
main_contrasts=(
    "lr > sr | pp | GD | LS"
    "audio > visual"
    "obj > pp | lr"
    "obj > pp | audio | lr"
    "obj > pp | visual | lr"
    "lr > sr | pp"
    "lr > sr | audio | pp"
    "lr > sr | visual | pp"
    "lr > sr | pp | GD"
    "lr > sr | audio | pp | GD"
    "lr > sr | visual | pp | GD"
    "GD > GS | sr"
    "GD > GS | audio | sr"
    "GD > GS | visual | sr"
    "GD > GS | audio | lr | pp"
    "GD > GS | visual | lr | pp"
    "GD > GS | lr | pp"
    "GD > GS | audio | lr | obj"
    "GD > GS | visual | lr | obj"
    "GD > GS | lr | obj"
)

# List for all combinations of contrasts
all_contrasts=(
    # audio > visual
    "audio > visual"
    "audio > visual | speech"
    "audio > visual | write"
    
    # speech > write
    "speech > write"
    "speech > write | audio"
    "speech > write | visual"
    
    # long > short
    "long > short"
    "long > short | audio"
    "long > short | visual"
    "long > short | speech"
    "long > short | write"
    "long > short | audio | speech"
    "long > short | audio | write"
    "long > short | visual | speech"
    "long > short | visual | write"
    
    # real > pseudo
    "real > pseudo"
    "real > pseudo | audio"
    "real > pseudo | visual"
    "real > pseudo | speech"
    "real > pseudo | write"
    "real > pseudo | audio | speech"
    "real > pseudo | audio | write"
    "real > pseudo | visual | speech"
    "real > pseudo | visual | write"
    
    # complex > simple
    "complex > simple"
    "complex > simple | audio"
    "complex > simple | visual"
    "complex > simple | speech"
    "complex > simple | write"
    "complex > simple | audio | speech"
    "complex > simple | audio | write"
    "complex > simple | visual | speech"
    "complex > simple | visual | write"
    
    # high > low | real
    "high > low | real | audio"
    "high > low | real | visual"
    "high > low | real | audio | speech"
    "high > low | real | audio | write"
    "high > low | real | visual | speech"
    "high > low | real | visual | write"
)

# --- Process User Input and Run Analysis ---

if [ "$1" == "--all" ]; then
    echo "Running all combinations of contrasts..."
    contrasts_to_run=("${all_contrasts[@]}")
elif [ "$1" == "--main" ]; then
    echo "Running main contrasts only..."
    contrasts_to_run=("${main_contrasts[@]}")
else
    echo "Invalid option. Please use --all or --main."
    echo "Example: ./run_analysis.sh --all"
    exit 1
fi

# Loop and run the analysis for the selected contrasts
for contrast_name in "${contrasts_to_run[@]}"; do
    echo "Running analysis for contrast: $contrast_name"
    python3 main_fMRI_analysis.py --contrast-name "$contrast_name"
    echo "----------------------------------------"
done

echo "✅ Analysis complete."
