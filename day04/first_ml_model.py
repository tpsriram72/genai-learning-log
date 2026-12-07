from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier


# 1. Data: 569 real patient records with 30 measurements each,
#    labelled by doctors as malignant (0) or benign (1). This is SUPERVISED learning.


x, y = load_breast_cancer(return_X_y= True)
print(f"Total records: {len(x)}")


# 2. Split: 70% train, 30% test. random_state=42 makes the split repeatable.
x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.3, random_state=42
)
print(f"Training: {len(x_train)}, Test: {len(x_test)}")

# 3. Train 3 models of different complexity and compare their scores
for depth in [1, 3, None]:
    model = DecisionTreeClassifier(max_depth=depth, random_state=42)
    model.fit(x_train, y_train)
    train_score = model.score(x_train, y_train)
    test_score = model.score(x_test, y_test)
    print(f"Depth {depth}: train {train_score:.1%}. test {test_score:.1%}, gap {train_score - test_score:.1%}")

# 4. INFERENCE: use the last model on one new patient record
prediction = model.predict(x_test[:1])
print(f"prediction for one new patient: {'benign' if prediction[0] == 1 else 'malignant'}")