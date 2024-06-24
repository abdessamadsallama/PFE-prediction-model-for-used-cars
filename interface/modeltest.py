from joblib import load
import pandas as pd

predictionModel = load("finalized_model.joblib")
cityindex = 21
cv = 8
boite = 0
pre = 1
anne = 2020
kilo = 164999.5
marque = 3
origine  = 3
model =246 
carb = 0


data_dict = {
    'city' :cityindex,
	'Puissance Fiscale'	: cv,
    'Boite Vitesse' : boite,	
    'Première main' :pre,
    'Année-Modèle' : anne,	
    'Kilométrage':kilo,	
    'Marque' : marque,	
    'Origine' : origine,	
    'Modèle' : model,	
    'carburant' : carb	
}

df = pd.DataFrame()
df = pd.concat([df, pd.DataFrame(data_dict, index=[0])], ignore_index="True")

price = 348000 
print("actual price : ",price)
print(data_dict)
df
print(df)
predictedPrice = predictionModel.predict(df)


print("predected price : ",predictedPrice)




