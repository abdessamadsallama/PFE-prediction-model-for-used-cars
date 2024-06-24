# Used Car Price Prediction
## Overview
This project aims to develop a model to predict the price of used cars. The data for this project was scraped from Avito, processed, and then used to train a machine learning model. The project includes data cleaning, feature selection, model training, performance evaluation, and a simple interface for predictions.

## Table of Contents
* [Project Structure](#project-structure) 
* [Installation](#Installation) *
* [Data Collection](#Data-Collection)
* [Data Cleaning](#Data-Cleaning) 
* [Feature Selection](#Feature-Selection) 
* [Model Training](#Model-Training) 
* [Interface](#Interface) 
* [Usage](#Usage) 
* [Contributing](#Contributing) 
* [License](#license) 

## Project Structure
|-- data/
|   |-- raw_data.xlsx
|   |-- cleaned_data.xlsx
|-- models/
|   |-- initial_model.pkl
|   |-- final_model.pkl
|-- notebooks/
|   |-- data_scraping.ipynb
|   |-- data_cleaning.ipynb
|   |-- feature_selection.ipynb
|   |-- model_training.ipynb
|   |-- performance_evaluation.ipynb
|-- interface/
|   |-- app.py
|-- README.md
|-- requirements.txt
## Installation
Clone the repository:


git clone https://github.com/yourusername/used-car-price-prediction.git
cd used-car-price-prediction
Create and activate a virtual environment (optional but recommended):


python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`

Install the required packages:


pip install -r requirements.txt

## Data Collection

Data was scraped from Avito using a custom Python script. The raw data is stored in the data/raw_data.xlsx file. The data scraping process is documented in the notebooks/data_scraping.ipynb notebook.

## Data Cleaning

The raw data was cleaned to remove any inconsistencies, handle missing values, and prepare it for modeling. The cleaned data is saved in data/cleaned_data.xlsx. The cleaning process is detailed in the notebooks/data_cleaning.ipynb notebook.

## Feature Selection

Feature selection was performed to identify the most important features for the model. This step is crucial to improve the model's performance and reduce overfitting. The feature selection process is described in notebooks/feature_selection.ipynb.

## Model Training

The model was trained using the cleaned data with selected features. Two models were created:

initial_model.pkl: Trained on all features.
final_model.pkl: Trained on selected features after feature selection.
The training process is documented in notebooks/model_training.ipynb.

## Performance Evaluation

The performance of the models was evaluated using various metrics like Mean Absolute Error (MAE), Mean Squared Error (MSE), and R-squared (R²). The evaluation is detailed in notebooks/performance_evaluation.ipynb.

## Interface

A simple interface was created to allow users to input car details and get the predicted price. The interface is implemented using a Python web framework (e.g., Flask) and is located in the interface/app.py file.

## Usage
Start the interface:


python interface/app.py
Open your web browser and go to http://localhost:5000.

Enter the car details and get the predicted price.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any changes or additions you would like to see.

## License
This project is licensed under the MIT License. See the LICENSE file for more details.

License
This project is licensed under the MIT License. See the LICENSE file for more details.
