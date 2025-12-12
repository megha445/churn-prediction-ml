import pandas as pd
from sklearn.model_selection import train_test_split


def load_data(path: str) -> pd.DataFrame:
    """
    Load CSV data from the given path.
    """
    try:
        df = pd.read_csv(path)
        return df
    except Exception as e:
        raise Exception(f"Error loading data: {e}")


def clean_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    """
    Handle missing values:
    - Drop rows with too many missing values.
    - Fill numerical missing values with median.
    - Fill categorical values with mode.
    """
    df = df.copy()

    # Drop rows with >50% missing
    df = df[df.isnull().mean(axis=1) < 0.5]

    # Fill numeric
    num_cols = df.select_dtypes(include=['number']).columns
    for col in num_cols:
        df[col] = df[col].fillna(df[col].median())

    # Fill categorical
    cat_cols = df.select_dtypes(include=['object']).columns
    for col in cat_cols:
        df[col] = df[col].fillna(df[col].mode()[0])

    return df


def train_test_split_data(df: pd.DataFrame, target_col: str, test_size=0.2, random_state=42):
    """
    Split dataset into X_train, X_test, y_train, y_test.
    """
    X = df.drop(target_col, axis=1)
    y = df[target_col]

    return train_test_split(X, y, test_size=test_size, random_state=random_state)
