from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
import joblib
import pandas as pd
import numpy as np
import datetime
import random 

app = FastAPI()
template = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
def Page(request: Request):
    return template.TemplateResponse("page.html", {"request": request})

model = joblib.load("modele.pkl")


@app.post("/predict",response_class=HTMLResponse)
async def predict(request: Request,
                  tension:float=Form(...),
                  courant:float=Form(...),
                  temp_cable:float=Form(...),
                  temp_batterie :float=Form(...)
                  ):
    
    puissance=tension * courant 
    ratio= courant / tension
    

    # Calculs
    X = [[
    tension,
    courant,
    temp_cable,
    temp_batterie,
    puissance,
    ratio]]


    pred = model.predict(X)[0]
    

    return template.TemplateResponse("page.html",{"request": request, "prediction":f" Pour cette observqtion :\n\n - tension : {tension} V\n- Courant : {courant} A\n- Puissance : {puissance} W\n- Ratio : {ratio}\n - La temperature du cable :{temp_cable} °C \n- La temperature de la batterie : {temp_batterie} °C\n\nL'IA predit que c'est :{pred}\n" })



    """tension = round(np.random.uniform(1.0, 14.0),3)
    courant = round(np.random.uniform(1.0, 50.0),3) 
    temp_cable = round(np.random.uniform(35, 70),3)
    puissance = round(tension * courant, 2)
    heure = datetime.datetime.now().isoformat()
    ratio = round(courant / (tension + 0.1),3)
    temp_batterie = round(random.uniform(25, 45), 2)
    """