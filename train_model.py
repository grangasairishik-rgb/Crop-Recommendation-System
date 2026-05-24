import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier


# =====================================================
# LOAD CLEANED DATASET
# =====================================================

DATASET_PATH = "cleaned_crop_recommendation.csv"

df = pd.read_csv(DATASET_PATH)


# =====================================================
# FEATURES AND TARGET
# =====================================================

X = df.drop("label", axis=1)

y = df["label"]


# =====================================================
# TRAIN TEST SPLIT
# =====================================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


# =====================================================
# MODEL TRAINING
# =====================================================

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)


# =====================================================
# TRAINING STATUS
# =====================================================

print("\n====== Model Training Completed ======\n")

print(f"Training samples: {len(X_train)}")

print(f"Testing samples: {len(X_test)}")