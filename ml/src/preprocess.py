"""Load, clean and split the job data."""
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from config import CATEGORICAL, NUMERIC, FEATURES, TARGET, RAW_CSV

def load_clean(path=RAW_CSV):
    df = pd.read_csv(path, parse_dates=["reported_at"])
    df = df.drop_duplicates(subset="job_id")
    for col in CATEGORICAL:                       # fix inconsistent labels eg: "Joint Failure "
        df[col] = df[col].astype(str).str.strip().str.lower().str.replace(" ", "_")
    df = df.dropna(subset=[TARGET])
    df = df[df[TARGET] > 0]
    return df

def time_split(df, test_frac=0.2):
    """Train on the past, test on the most recent jobs (more realistic than a random split)."""
    df = df.sort_values("reported_at")
    cut = int(len(df) * (1 - test_frac))
    train, test = df.iloc[:cut], df.iloc[cut:]
    return train[FEATURES], test[FEATURES], train[TARGET], test[TARGET]

def build_preprocessor():
    num = Pipeline([("imp", SimpleImputer(strategy="median")), ("sc", StandardScaler())])
    cat = Pipeline([("imp", SimpleImputer(strategy="most_frequent")),
                    ("oh", OneHotEncoder(handle_unknown="ignore"))])
    return ColumnTransformer([("num", num, NUMERIC), ("cat", cat, CATEGORICAL)])