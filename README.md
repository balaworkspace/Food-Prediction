# Food Classification and Calorie Prediction

A Flask web app that recognises a dish from an uploaded photo and shows its nutrition values. It also has a page that checks whether a diet is balanced.

## What it does

- Recognises 20 dishes, such as idli, masala dosa, samosa and pizza, with an Inception-v3 image model
- Shows protein, carbohydrates, fat, fibre and calories for the dish
- Predicts whether a mix of grains, vegetables, fruits and protein is healthy, using a random forest classifier
- Shows the accuracy and F1 score of the diet models on the `/model` page
- Has registration and login, with bcrypt-hashed passwords

## Built with

Python, Flask, TensorFlow, scikit-learn, pandas and SQLite

## Run it

1. Install the packages: `pip install -r requirements.txt tensorflow`
2. Put the trained model at `model.h5` in this folder. It is not in the repository because of its size (about 178 MB).
3. Start the app: `python app.py`
4. Open http://127.0.0.1:8000

Set the `SECRET_KEY` environment variable to keep people signed in after a restart. The database and uploaded photos are created on your computer and are ignored by Git.

## Files

- `app.py`: the web app and image prediction
- `PreProcessing.py`: prepares the diet data and trains the diet models
- `indian-food-classification-using-tensorflow.ipynb`: image model training notebook
- `test/`: sample images for the 20 dishes

The training notebook uses the Indian Food Classification dataset from Kaggle.
