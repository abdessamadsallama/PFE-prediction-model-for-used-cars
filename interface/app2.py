from flask import Flask, render_template, request
import pandas as pd
import joblib 
from joblib import load



app = Flask(__name__)


marques_file_path = 'marques_and_models.csv'
df = pd.read_csv(marques_file_path)


cities_file_path = 'city.xlsx'
cities_df = pd.read_excel(cities_file_path)
cities = cities_df['city'].tolist()  
predictionModel = load("finalized_model.joblib")

modelsindex = pd.read_excel("array_data.xlsx")["model"].tolist()


marqueindex = pd.read_excel("marqueindex.xlsx")["marque"].tolist()




@app.route('/', methods=['GET', 'POST'])
def index():
    marques = df['marque'].tolist()
    print(marques)
    selected_marque = None
    selected_marqueinn = -1
    models = []
    selected_model = None
    selected_modelinn = -1
    selected_city = None
    selected_cityinn = -1
    premier_main = None
    kilometrage = None
    carburant = None
    boitevitesse = None
    origine = None
    prediction = None
    cv = 0
    annemodel = 0
    predectedprice = None
    
    if request.method == 'POST':
        selected_marque = request.form.get('marque')
        print(selected_marque)
        if selected_marque:
            models = eval(df[df['marque'] == selected_marque]['models'].values[0])
            print(models)
            selected_model = request.form.get('model')
            print(models)
        selected_city = request.form.get('city')
        premier_main = request.form.get('premier_main')
        kilometrage = request.form.get('kilometrage')
        carburant = request.form.get('carburant')
        boitevitesse = request.form.get('boitevitesse')
        origine = request.form.get('origine')
        cv = request.form.get('cv')
        annemodel = request.form.get('annemodel')
        print(annemodel,selected_city)
        try:
            selected_cityinn = cities.index(selected_city)
            print(selected_cityinn)
        except ValueError: 
            selected_cityinn = -1
        try:
            selected_marqueinn = marqueindex.index(selected_marque)
        except ValueError : 
            selected_marqueinn = -1
        try:
            selected_modelinn = modelsindex.index(selected_model)
            print(selected_modelinn)
        except ValueError :
            selected_modelinn = -1
        data_dict = {}
        if all([selected_marque, selected_model, selected_city, premier_main, kilometrage, carburant, boitevitesse, origine,cv]):
            input_data = {
                'city':selected_cityinn, 
                'Puissance Fiscale':int(cv),
                'Boite Vitesse':int(boitevitesse),
                'Première main':int(premier_main),
                'Année-Modèle':int(annemodel),
                'Kilométrage':float(kilometrage),
                'Marque':selected_marqueinn, 
                'Origine':int(origine),
                'Modèle':selected_modelinn,
                'carburant':int(carburant)
            }
            data_dict = input_data
            print(data_dict)
            resdf = pd.DataFrame()
            resdf = pd.concat([resdf, pd.DataFrame(data_dict, index=[0])], ignore_index="True")
            print(resdf)
            print(predictionModel.predict(resdf))
            prediction = predictionModel.predict(resdf)
            predectedprice = format(prediction[0],',.2f')
            print(predectedprice)
            

    return render_template ('ind.html', 
                           marques=marques, 
                           models=models, 
                           selected_marque=selected_marque, 
                           selected_model=selected_model, 
                           cities=cities, 
                           selected_city=selected_city, 
                           premier_main=premier_main, 
                           kilometrage=kilometrage, 
                           carburant=carburant, 
                           boitevitesse=boitevitesse, 
                           origine=origine, 
                           predectedprice=predectedprice,
                           selected_cityin = selected_cityinn,
                           cv = cv,
                           annemodel = annemodel,
                           selected_marqueinn = selected_marqueinn,
                           selected_modelinn = selected_modelinn
                           )
if __name__ == '__main__':
    app.run(debug=True)
