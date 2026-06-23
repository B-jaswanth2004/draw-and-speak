from sklearn.datasets import fetch_openml
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score
import joblib

print("📦 Loading MNIST dataset...")
mnist = fetch_openml('mnist_784', version=1)
X, y = mnist.data / 255.0, mnist.target.astype('int')  # normalize

# Reduce data size to speed up training (optional)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print("🧠 Training MLP Classifier...")
clf = MLPClassifier(hidden_layer_sizes=(100,), max_iter=20, verbose=True)
clf.fit(X_train, y_train)

print("✅ Training complete.")
print("🎯 Accuracy:", accuracy_score(y_test, clf.predict(X_test)))

joblib.dump(clf, "model.pkl")
print("📁 Model saved as model.pkl")
