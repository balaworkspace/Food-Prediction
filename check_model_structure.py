import h5py
import json
import os

print("=" * 70)
print("MODEL FILE INSPECTION")
print("=" * 70)

files_to_check = {
    'test/model.h5': 'Model used by Flask app',
    'model.h5': 'Default model',
    'best_model_101class.hdf5': '101-class model'
}

for filepath, description in files_to_check.items():
    print(f"\n{filepath} - {description}")
    print(f"Exists: {os.path.exists(filepath)}")
    
    if os.path.exists(filepath):
        try:
            with h5py.File(filepath, 'r') as hf:
                print(f"  HDF5 keys: {list(hf.keys())}")
                
                # Try to find model config
                if 'model_config' in hf.attrs:
                    config = json.loads(hf.attrs['model_config'])
                    # Find output layer
                    if 'config' in config and 'layers' in config['config']:
                        layers = config['config']['layers']
                        if layers:
                            last_layer = layers[-1]
                            print(f"  Last layer: {last_layer.get('class_name', 'Unknown')}")
                            if 'config' in last_layer:
                                units = last_layer['config'].get('units', 'N/A')
                                print(f"  Output units: {units}")
                
                # Check model weights structure
                if 'model_weights' in hf:
                    weight_groups = list(hf['model_weights'].keys())
                    print(f"  Total weight groups: {len(weight_groups)}")
                    print(f"  Last few layers: {weight_groups[-3:]}")
                    
        except Exception as e:
            print(f"  Error reading file: {e}")

print("\n" + "=" * 70)
print("SUMMARY")
print("=" * 70)
print("""
Food classes in test folder: 20

Expected output configuration:
- test/model.h5 should have 20 output units (Dense layer with softmax)
- model.h5 should have 20 output units
- best_model_101class.hdf5 should have 101 output units (NOT compatible with app.py)

Current app.py configuration: Handles 20 food classes (indices 0-19)
""")
