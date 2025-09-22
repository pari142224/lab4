# check_models.py
"""
Check if the saved models exist and can be loaded
"""

import os
from joblib import load

# Define saved model file paths
svm_model_path = "svm_model.joblib"
dt_model_path = "dt_model.joblib"

# Check if models exist
for model_path in [svm_model_path, dt_model_path]:
    if os.path.exists(model_path):
        print(f"✅ {model_path} exists.")
        # Try loading
        try:
            model = load(model_path)
            print(f"   Loaded {model_path} successfully!")
        except Exception as e:
            print(f"   ❌ Failed to load {model_path}: {e}")
    else:
        print(f"❌ {model_path} not found!")
