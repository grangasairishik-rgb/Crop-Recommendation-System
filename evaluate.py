# evaluate.py

from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
from train_model import main


def evaluate_model(model, X_test, y_test):
    """
    Evaluate trained model using test data.
    """

    # Make predictions
    y_pred = model.predict(X_test)

    # Accuracy
    accuracy = accuracy_score(y_test, y_pred)

    print("\n===== Model Evaluation =====")
    print(f"Accuracy: {accuracy:.4f}")

    # Confusion Matrix
    print("\nConfusion Matrix:")
    print(confusion_matrix(y_test, y_pred))

    # Classification Report
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))


def main_evaluation():
    """
    Complete evaluation pipeline.
    """

    # Get trained model + test data from train_model.py
    model, X_test, y_test = main()

    # Evaluate
    evaluate_model(model, X_test, y_test)


if __name__ == "__main__":
    main_evaluation()