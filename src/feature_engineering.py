import pandas as pd
from sklearn.preprocessing import LabelEncoder, StandardScaler


def encode_categorical(df: pd.DataFrame) -> pd.DataFrame:
    """
    Label encode categorical columns.
    """
    df = df.copy()
    le = LabelEncoder()

    cat_cols = df.select_dtypes(include=['object']).columns

    for col in cat_cols:
        df[col] = le.fit_transform(df[col])

    return df


def scale_features(X_train, X_test):
    """
    Standard scaling for numerical features.
    """
    scaler = StandardScaler()

    num_cols = X_train.select_dtypes(include=['number']).columns

    X_train[num_cols] = scaler.fit_transform(X_train[num_cols])
    X_test[num_cols] = scaler.transform(X_test[num_cols])

    return X_train, X_test
