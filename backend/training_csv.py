import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense
from tensorflow.keras.callbacks import EarlyStopping
from tensorflow.keras.models import save_model

# Load data
df = pd.read_csv("datasets/survey lung cancer.csv")

# Encode categorical features
le = LabelEncoder()
for col in df.columns:
    if df[col].dtype == 'object':
        df[col] = le.fit_transform(df[col])

# Separate features and labels
X = df.drop("LUNG_CANCER", axis=1)
y = df["LUNG_CANCER"]  # Already encoded (0 or 1)

# Scale the data
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Split
X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42)

# Build model
model = Sequential([
    Dense(64, activation='relu', input_shape=(X_train.shape[1],)),
    Dense(32, activation='relu'),
    Dense(1, activation='sigmoid')
])

model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])

# Train
model.fit(X_train, y_train, epochs=50, batch_size=16, validation_split=0.2,
          callbacks=[EarlyStopping(patience=5, restore_best_weights=True)])

# Save model and scaler
model.save("models/lung_survey_model.h5")
import joblib
joblib.dump(scaler, "models/lung_survey_scaler.pkl")
joblib.dump(le, "models/lung_survey_label_encoder.pkl")
