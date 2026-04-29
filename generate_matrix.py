import os
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import confusion_matrix, classification_report
from deepface import DeepFace
import numpy as np

# --- CONFIGURATION ---
# Create a folder 'test_data' and put subfolders like 'asian', 'white', 'indian'
# Put 5 images in each subfolder to test the accuracy.
TEST_DATA_PATH = "test_data" 

def generate_evaluation_metrics():
    print("Starting Model Evaluation... (This may take time)")
    
    y_true = []
    y_pred = []
    labels = []

    # 1. Walk through the test_data folder
    if not os.path.exists(TEST_DATA_PATH):
        print(f"ERROR: Folder '{TEST_DATA_PATH}' not found.")
        print("Please create 'test_data' folder with subfolders (e.g., 'asian', 'white') containing images.")
        return

    for label in os.listdir(TEST_DATA_PATH):
        label_path = os.path.join(TEST_DATA_PATH, label)
        if os.path.isdir(label_path):
            labels.append(label)
            print(f"Testing Class: {label.upper()}...")
            
            for img_file in os.listdir(label_path):
                if img_file.lower().endswith(('.png', '.jpg', '.jpeg')):
                    img_path = os.path.join(label_path, img_file)
                    
                    try:
                        # Run DeepFace on this image
                        obj = DeepFace.analyze(img_path=img_path, actions=['race'], enforce_detection=False)[0]
                        predicted_race = obj['dominant_race']
                        
                        # Normalize names (DeepFace uses specific names)
                        # You might need to map your folder names to DeepFace outputs
                        # DeepFace outputs: 'asian', 'indian', 'black', 'white', 'middle eastern', 'latino hispanic'
                        
                        y_true.append(label) # Your folder name
                        y_pred.append(predicted_race) # Model prediction
                        
                    except Exception as e:
                        print(f"Skipped {img_file}: {e}")

    # 2. Generate Confusion Matrix Plot
    if len(y_true) > 0:
        unique_labels = sorted(list(set(y_true + y_pred)))
        cm = confusion_matrix(y_true, y_pred, labels=unique_labels)
        
        plt.figure(figsize=(10, 8))
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=unique_labels, yticklabels=unique_labels)
        plt.xlabel('Predicted Label')
        plt.ylabel('True Label')
        plt.title('Confusion Matrix - DeepFace Analysis')
        
        plt.savefig('project_plots/confusion_matrix.png', dpi=300)
        print("Success! Saved 'confusion_matrix.png' to project_plots folder.")
        
        # Print Text Report (Precision/Recall)
        print("\n--- CLASSIFICATION REPORT ---")
        print(classification_report(y_true, y_pred))
    else:
        print("No data found to test.")

if __name__ == "__main__":
    generate_evaluation_metrics()