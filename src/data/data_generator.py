import pandas as pd
import numpy as np

def generate_data(n=500):
    np.random.seed(42)

    df = pd.DataFrame({
        'age': np.random.randint(22, 50, n),
        'experience': np.random.randint(1, 20, n),
        'salary': np.random.randint(20000, 100000, n),
        'department': np.random.choice(['HR', 'IT', 'Sales'], n),
        'training_hours': np.random.randint(0, 50, n),
        'projects_completed': np.random.randint(1, 20, n)
    })

    df['performance'] = np.where(
        (df['projects_completed'] > 10) & (df['training_hours'] > 20),
        'High',
        np.where(df['projects_completed'] > 5, 'Medium', 'Low')
    )

    df.to_csv("data/synthetic/employee_synthetic.csv", index=False)
    return df