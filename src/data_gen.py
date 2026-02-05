import pandas as pd
import numpy as np
import os

def generate_ab_data(n_users=1000, control_rate=0.12, treatment_rate=0.15, seed=42):
    """
    Generates a synthetic A/B test dataset.

    Assumptions:
    - Independent users
    - Random assignment
    - Stable conversion probabilities
    - No user interference
    """
    np.random.seed(seed)

    control_size = int(n_users * 0.48)
    treatment_size = n_users - control_size

    data = pd.DataFrame({
        'group': ['control']*control_size + ['treatment']*treatment_size,
        'converted': np.append(
            np.random.binomial(1, control_rate, control_size),
            np.random.binomial(1, treatment_rate, treatment_size)
        )
    })

    os.makedirs('data', exist_ok=True)
    data.to_csv('data/ab_results.csv', index=False)
    print("Data generated and saved to data/ab_results.csv")

    return data
