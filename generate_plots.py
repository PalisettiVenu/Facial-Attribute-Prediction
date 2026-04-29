import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os
from deepface import DeepFace
import mediapipe as mp
import cv2

# Configure aesthetics for Academic Report
sns.set_theme(style="whitegrid")
plt.rcParams.update({'font.family': 'serif', 'font.size': 12})

OUTPUT_FOLDER = 'project_plots'
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

def plot_model_comparison():
    """
    PLOT 1: Comparative Analysis (Literature Survey)
    Justifies why we use DeepFace/ArcFace over others.
    Data based on LFW (Labeled Faces in the Wild) benchmark accuracy.
    """
    print("Generating Model Comparison Plot...")
    
    models = ['DeepFace', 'ArcFace', 'FaceNet', 'VGG-Face', 'OpenFace']
    accuracy = [97.53, 99.53, 99.63, 98.78, 93.80] # Standard LFW Benchmarks
    
    plt.figure(figsize=(10, 6))
    colors = ['#bdc3c7', '#4f46e5', '#bdc3c7', '#bdc3c7', '#bdc3c7'] # Highlight ArcFace/DeepFace
    
    ax = sns.barplot(x=models, y=accuracy, palette=colors)
    
    # Add numbers on top
    for p in ax.patches:
        ax.annotate(f'{p.get_height()}%', (p.get_x() + p.get_width() / 2., p.get_height()),
                    ha='center', va='center', xytext=(0, 9), textcoords='offset points')

    plt.ylim(90, 100)
    plt.title("Accuracy Comparison on LFW Benchmark", fontsize=14, fontweight='bold')
    plt.ylabel("Accuracy (%)")
    plt.xlabel("Model Architecture")
    
    save_path = os.path.join(OUTPUT_FOLDER, '1_model_comparison.png')
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    print(f"Saved: {save_path}")
    plt.close()

def plot_race_distribution(image_path):
    """
    PLOT 2: Result Analysis (For a specific sample image)
    Shows the probability distribution of the race prediction.
    """
    print(f"Generating Race Distribution Plot for {image_path}...")
    
    try:
        obj = DeepFace.analyze(img_path=image_path, actions=['race'], enforce_detection=False)[0]
        race_probs = obj['race']
        
        # Sort data
        sorted_race = dict(sorted(race_probs.items(), key=lambda item: item[1], reverse=True))
        labels = list(sorted_race.keys())
        values = list(sorted_race.values())
        
        plt.figure(figsize=(8, 5))
        sns.barplot(x=values, y=labels, palette="viridis")
        
        plt.title("Race Prediction Confidence Distribution", fontsize=14, fontweight='bold')
        plt.xlabel("Probability (%)")
        plt.ylabel("Ethnic Group")
        plt.xlim(0, 100)
        
        save_path = os.path.join(OUTPUT_FOLDER, '2_race_distribution.png')
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Saved: {save_path}")
        plt.close()
        
    except Exception as e:
        print(f"Error generating race plot: {e}")

def plot_geometry_topology(image_path):
    """
    PLOT 3: Methodology Visualization (The Mesh)
    Plots the raw 468 landmarks on a graph to explain the geometry engine.
    """
    print("Generating Geometry Topology Plot...")
    
    mp_face_mesh = mp.solutions.face_mesh
    image = cv2.imread(image_path)
    
    if image is None:
        print("Image not found for geometry plot.")
        return

    with mp_face_mesh.FaceMesh(static_image_mode=True, max_num_faces=1) as face_mesh:
        results = face_mesh.process(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
        
        if not results.multi_face_landmarks:
            print("No face detected for geometry plot.")
            return

        # Extract X, Y coordinates
        landmarks = results.multi_face_landmarks[0].landmark
        h, w, _ = image.shape
        x_vals = [lm.x * w for lm in landmarks]
        y_vals = [-lm.y * h for lm in landmarks] # Invert Y for plotting (Matplotlib origin is bottom-left)
        
        plt.figure(figsize=(6, 6))
        plt.scatter(x_vals, y_vals, s=2, c='#4f46e5', alpha=0.8)
        plt.title("Facial Landmark Topology (468 Points)", fontsize=14, fontweight='bold')
        plt.axis('off') # Turn off axis for clean look
        
        save_path = os.path.join(OUTPUT_FOLDER, '3_geometry_topology.png')
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Saved: {save_path}")
        plt.close()

if __name__ == "__main__":
    # --- CONFIGURATION ---
    # Put the name of a real image you have tested here to generate plots for it
    TEST_IMAGE = "static/uploads/test_face.jpg" 
    
    # 1. Generate Comparison (Does not need image)
    plot_model_comparison()
    
    # 2 & 3. Generate Analysis Plots (Needs Image)
    if os.path.exists(TEST_IMAGE):
        plot_race_distribution(TEST_IMAGE)
        plot_geometry_topology(TEST_IMAGE)
    else:
        print(f"\nWARNING: Could not find {TEST_IMAGE}")
        print("Please rename one of your uploaded images to 'test_face.jpg' and place it in 'static/uploads/'")
        print("Then run this script again to generate plots 2 and 3.")