import pandas as pd
import joblib
data = pd.read_csv("airsafe_merged_dataset.csv")

print(data.head())

print("\nColumn names:")
print(data.columns.tolist())

X = data.drop("kategori", axis=1)
y = data["kategori"]

print("\nInput data:")
print(X.head())

print("\nOutput data:")
print(y.head())

#putting in the dataset to train / test
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("\nTraining data size:", len(X_train))
print("Testing data size:", len(X_test))

#make and train deccisiontree
from sklearn.tree import DecisionTreeClassifier

model = DecisionTreeClassifier(
    class_weight="balanced",
    random_state=42
)

from sklearn.calibration import CalibratedClassifierCV
model.fit(X_train, y_train)
#
print("\nTree Depth:", model.get_depth())
print("Number of Leaves:", model.get_n_leaves())
leaf_samples = model.tree_.n_node_samples
leaf_nodes = model.tree_.children_left == -1

print("\nSmallest Leaf:", leaf_samples[leaf_nodes].min())
print("Largest Leaf:", leaf_samples[leaf_nodes].max())
#
joblib.dump(model, "airsafe_model.pkl")
calibrated_model = CalibratedClassifierCV(
    estimator=DecisionTreeClassifier(
    class_weight="balanced",
    random_state=42
    ),
    method="sigmoid",
    cv=5
)

calibrated_model.fit(X_train, y_train)

joblib.dump(calibrated_model, "airsafe_calibrated_model.pkl")

#checking accuracy (93%)
from sklearn.metrics import accuracy_score

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy:", accuracy * 100, "%")




#checking precision of each category (classification report)
from sklearn.metrics import classification_report

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

#fixing accuracy : using matrix Baik and Sedang mixed up
from sklearn.metrics import confusion_matrix

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred, labels=["BAIK", "SEDANG", "TIDAK SEHAT"]))

#finding the error
mistakes = X_test[(y_test == "BAIK") & (y_pred == "SEDANG")]

print("\nBAIK predicted as SEDANG:")
print(mistakes)
comparison = pd.DataFrame({
    "Actual": y_test[(y_test == "BAIK") & (y_pred == "SEDANG")],
    "Predicted": y_pred[(y_test == "BAIK") & (y_pred == "SEDANG")]
})

print(comparison)

