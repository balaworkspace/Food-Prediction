import os
import tensorflow as tf
from tensorflow.keras.models import load_model

# Define paths
base_dir = os.path.dirname(os.path.abspath(__file__))
test_model_path = os.path.join(base_dir, 'test', 'model.h5')
default_model_path = os.path.join(base_dir, 'model.h5')
best_model_path = os.path.join(base_dir, 'best_model_101class.hdf5')

# Check which model exists and load it
models_to_check = {
    'test/model.h5': test_model_path,
    'model.h5': default_model_path,
    'best_model_101class.hdf5': best_model_path
}

print("=" * 70)
print("MODEL VERIFICATION FOR FOOD CLASSIFICATION PROJECT")
print("=" * 70)

# Food classes in test folder (20 classes)
food_classes = [
    'burger', 'butter_naan', 'chai', 'chapati', 'chole_bhature',
    'dal_makhani', 'dhokla', 'fried_rice', 'idli', 'jalebi',
    'kaathi_rolls', 'kadai_paneer', 'kulfi', 'masala_dosa', 'momos',
    'paani_puri', 'pakode', 'pav_bhaji', 'pizza', 'samosa'
]

print(f"\nExpected Food Classes: {len(food_classes)}")
for i, food in enumerate(food_classes):
    print(f"  {i}: {food.replace('_', ' ').title()}")

print("\n" + "=" * 70)
print("MODEL ANALYSIS")
print("=" * 70)

for model_name, model_path in models_to_check.items():
    print(f"\n\nChecking: {model_name}")
    print(f"Path: {model_path}")
    print(f"Exists: {os.path.exists(model_path)}")
    
    if os.path.exists(model_path):
        try:
            model = load_model(model_path)
            print(f"✓ Model loaded successfully")
            
            # Get output layer info
            output_layer = model.layers[-1]
            output_shape = model.output_shape
            
            print(f"\nModel Architecture:")
            print(f"  Input shape: {model.input_shape}")
            print(f"  Output shape: {output_shape}")
            print(f"  Last layer: {output_layer.name}")
            print(f"  Last layer type: {type(output_layer).__name__}")
            
            # Get number of units in output layer (for Dense/Softmax)
            if hasattr(output_layer, 'units'):
                num_classes = output_layer.units
                print(f"  Number of output classes: {num_classes}")
                
                if num_classes == 20:
                    print(f"  ✓ CORRECT: Model has 20 output classes (matches test folder)")
                else:
                    print(f"  ✗ MISMATCH: Model has {num_classes} classes, but test folder has 20 foods")
            
            # Show full model summary
            print(f"\nFull Model Summary:")
            model.summary()
            
        except Exception as e:
            print(f"✗ Error loading model: {str(e)}")
    else:
        print(f"✗ Model file not found")

print("\n" + "=" * 70)
print("RECOMMENDATION")
print("=" * 70)
print("\nBased on verification:")
print("- The app.py currently uses 20 hardcoded food classes (indices 0-19)")
print("- test/model.h5 should have 20 output units if trained on these foods")
print("- best_model_101class.hdf5 likely has 101 output units (mismatch)")
print("- Ensure test/model.h5 is being used and is properly trained on 20 foods")
