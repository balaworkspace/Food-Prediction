# Importing necessary Libraries
from flask_sqlalchemy import SQLAlchemy
from flask import Flask, render_template, request, redirect, flash, url_for,jsonify,session
from flask_login import UserMixin, login_user, LoginManager, login_required, logout_user, current_user
import pickle
import numpy as np
import warnings
from sklearn.exceptions import DataConversionWarning
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, SelectField, IntegerField
from wtforms.validators import InputRequired, Length, ValidationError, DataRequired
from flask_bcrypt import Bcrypt

# import Dependencies
import os
import numpy as np
import pandas as pd
from six import reraise
import tensorflow as tf
from tensorflow.keras.applications.inception_v3 import preprocess_input
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
from flask import Flask , redirect , url_for , request , render_template
from werkzeug.utils import secure_filename

from flask import Flask, render_template, url_for, request
import numpy as np
import PreProcessing
import sqlite3

pp = PreProcessing


# from flask_cors import CORS, cross_origin
# from com_in_utils.utils import decodeImage
# from predict import cancer

#Phishing 
# importing required libraries

# from sklearn.ensemble import GradientBoostingClassifier
# from feature import generate_data_set
# from flask import Flask, request, render_template
# import numpy as np
# import pandas as pd
# from newsapi import NewsApiClient
# from sklearn import metrics
# import warnings
# warnings.filterwarnings('ignore')
# # Gradient Boosting Classifier Model

# data = pd.read_csv("phishing.csv")
# # droping index column
# data = data.drop(['Index'], axis=1)
# # Splitting the dataset into dependant and independant fetature

# X = data.drop(["class"], axis=1)
# y = data["class"]

# # instantiate the model
# gbc = GradientBoostingClassifier(max_depth=4, learning_rate=0.7)

# # fit the model
# gbc.fit(X, y)


os.putenv('LANG', 'en_US.UTF-8')
os.putenv('LC_ALL', 'en_US.UTF-8')

# Ignoring User warnings and Data Conversion Warning
warnings.filterwarnings("ignore", category=UserWarning)
warnings.filterwarnings("ignore", category=DataConversionWarning)

# Establishing Flask Connection
app = Flask(__name__, template_folder='templates', static_folder='static')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test.db'
# Set SECRET_KEY to keep people signed in after a restart
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY') or os.urandom(32)

#
db = SQLAlchemy(app)
bcrypt = Bcrypt(app)
login_manager = LoginManager(app)



base_dir = os.path.dirname(os.path.abspath(__file__))
# new model in test folder (your request)
test_model_path = os.path.join(base_dir, 'test', 'model.h5')
default_model_path = os.path.join(base_dir, 'model.h5')

if os.path.exists(test_model_path):
    Model_path = test_model_path
elif os.path.exists(default_model_path):
    Model_path = default_model_path
else:
    raise FileNotFoundError('No model.h5 found in test/ or project root.')

model = load_model(Model_path)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True)
    password = db.Column(db.String(100))

    def __init__(self, username, password):
        self.username = username
        self.password = password


@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')



# Create a function to take and image and predict the class
def model_predict(img_path , model):
    print(img_path)
    img = image.load_img(img_path , target_size=(299 , 299))
    x = image.img_to_array(img)
    x = x / 255 
    x = np.expand_dims(x , axis = 0)
    preds = model.predict(x)
    preds = np.argmax(preds , axis = 1)
    if preds == 0:
        preds = "This Item is Burger, Protien: 17g, Carbn: 24g, Fat: 14g, Fiber: 0.9g, Calories: 295g"

    elif preds == 1:
        preds = "This Item is Butter Naan, Protien: 3.9g, Carbn: 22.9g, Fat: 11g, Fiber: 2-4g, Calories: 380g"

    elif preds == 2:
        preds = "This Item is Chai, Protien: 0.1g, Carbn: 30g, Fat: 0g, Fiber: 1g, Calories: 1g"

    elif preds == 3:
        preds = "This Item is Chapati, Protien: 4g, Carbn: 15g, Fat: 0.4g, Fiber: 2.5g, Calories: 104g"

    elif preds == 4:
        preds = "This Item is Chole Bhature, Protien: 281g, Carbn: 59g, Fat: 27g, Fiber: 11g, Calories: 500g"

    elif preds == 5:
        preds = "This Item is Dal Makhani, Protien: 7g, Carbn: 31.3g, Fat: 19g, Fiber: 2.8g, Calories: 280g"

    elif preds == 6:
        preds = "This Item is Dhokla, Protien: 150g, Carbn: 16g, Fat: 7.4g, Fiber: 4g, Calories: 152g"

    elif preds == 7:
        preds = "This Item is Fried Rice, Protien: 4.7g, Carbn: 31g, Fat: 2.3g, Fiber: 1.1g, Calories: 163g"

    elif preds == 8:
        preds = "This Item is Idli, Protien: 3g, Carbn: 10g, Fat: 0.4g, Fiber: 5g, Calories: 35-39g"

    elif preds == 9:
        preds = "This Item is Jalebi, Protien: 0.2g, Carbn: 55g, Fat: 30g, Fiber: 0.4g, Calories: 150g"

    elif preds == 10:
        preds = "This Item is Kaathi Rolls, Protien: 18g, Carbn: 60g, Fat: 0.5g, Fiber: 2g, Calories: 197g"
    
    elif preds == 11:
        preds = "This Item is Kadai Paneer, Protien: 66g, Carbn: 40g, Fat: 0.7g, Fiber: 28g, Calories: 200g"

    elif preds == 12:
        preds = "This Item is Kulfi, Protien: 6g, Carbn: 13.3g, Fat: 7.6g, Fiber: 23.9g, Calories: 200g"

    elif preds == 13:
        preds = "This Item is Masala Dosa, Protien: 15g, Carbn: 29g, Fat: 3.7g, Fiber: 100g, Calories: 300g"

    elif preds == 14:
        preds = "This Item is Momos, Protien: 3.4g, Carbn: 7.2g, Fat: 2.2g, Fiber: 0.4g, Calories: 175-280g"

    elif preds == 15:
        preds = "This Item is Paani Puri, Protien: 2.5g, Carbn: 30g, Fat: 152g, Fiber: 2.2g, Calories: 329g"

    elif preds == 16:
        preds = "This Item is Pakode, Protien: 0.4g, Carbn: 305g, Fat: 1.4g, Fiber: 10.7g, Calories: 200g"

    elif preds == 17:
        preds = "This Item is Pav Bhaji, Protien: 12g, Carbn: 63g, Fat: 11g, Fiber: 9.4g, Calories: 401g"

    elif preds == 18:
        preds = "This Item is Pizza, Protien: 11g, Carbn: 33g, Fat: 10g, Fiber: 2.3g, Calories: 266g"

    else:
        preds = "This Item is Samosa, Protien: 3.5g, Carbn: 24g, Fat: 25g, Fiber: 100g, Calories: 91g"

    return preds

#Defining a fucntion to convert user inputs and predict




@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'GET':
        return render_template('login.html')
    else:
        u = request.form['username']
        p = request.form['password']
        data = User.query.filter_by(username=u).first()
        if data is not None and bcrypt.check_password_hash(data.password, p):
            session['logged_in'] = True
            return redirect(url_for('service'))
        return render_template('index.html', message="Incorrect Details")


@login_manager.user_loader
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        try:
            hashed = bcrypt.generate_password_hash(request.form['password']).decode('utf-8')
            db.session.add(User(username=request.form['username'], password=hashed))
            db.session.commit()
            return redirect(url_for('login'))
        except:
            return render_template('login.html', message="User Already Exists")
    else:
        return render_template('register.html')
    


@app.route('/logout', methods=['GET', 'POST'])
def logout():
    session['logged_in'] = False
    return redirect(url_for('index'))



@login_manager.user_loader
@app.route('/service', methods=['GET','POST'])
def service():
        return render_template('service.html', xx=-1,)

@login_manager.user_loader
@app.route("/predict", methods=["GET", "POST"])
def prediction():
    if request.method == 'POST':
        if 'file' not in request.files:
            return render_template('result.html', PredictedResult='No file part in request. Please upload a valid image.', food_name='')
        f = request.files['file']
        if f.filename == '':
            return render_template('result.html', PredictedResult='No file selected. Please select an image.', food_name='')

        basepath = os.path.dirname(__file__)
        upload_dir = os.path.join(basepath, 'static', 'uploads')
        os.makedirs(upload_dir, exist_ok=True)

        filename = secure_filename(f.filename)
        file_path = os.path.join(upload_dir, filename)
        f.save(file_path)

        # Make Prediction
        preds = model_predict(file_path, model)

        return render_template('result.html', PredictedResult=preds, food_name=filename)

    return redirect(url_for('service'))

@app.route('/med_service')
def med_service():
    return render_template("med_service.html")

@app.route('/result',methods = ['POST'])
def result():
    grains = request.form['grains']
    vegetables = request.form['vegetables']
    fruits = request.form['fruits']
    protein = request.form['protein']      
    grains = float(grains)
    vegetables = float(vegetables)
    fruits = float(fruits)
    protein = float(protein)
    predictedResult = pp.healthy_diet(grains,vegetables,fruits,protein)
    print('Experience is ',predictedResult)
    return render_template('result.html', PredictedResult = predictedResult,)


@app.route('/doc_service')
def doc_service():  # put application's code here
    user = User.query.filter_by(id=current_user.id).first()

    return render_template("doc_service.html",id=user.id, name=user.firstname.upper(), age=user.age, gender=user.gender)

@app.route('/faq')
def faq():  # put application's code here
    return render_template("faq.html")

@app.route('/model')
def model_page():
    import PreProcessing
    metrics = PreProcessing.model_metrics
    ann_metrics = PreProcessing.ann_metrics
    return render_template('model.html', 
                           accuracy=metrics['accuracy'],
                           f1_score=metrics['f1_score'],
                           algorithm=metrics['algorithm'],
                           confusion_matrix=metrics['confusion_matrix'],
                           ann_accuracy=ann_metrics['accuracy'],
                           ann_f1_score=ann_metrics['f1_score'],
                           ann_algorithm=ann_metrics['algorithm'],
                           ann_confusion_matrix=ann_metrics['confusion_matrix'])

with app.app_context():
    db.create_all()
    app.run(host='127.0.0.1', port=8000, debug=os.environ.get('FLASK_DEBUG') == '1')
