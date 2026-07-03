import joblib

model=joblib.load("model.pkl")

scaler=joblib.load("scaler.pkl")

def predict_bill(units,members,ac,appliances):

    data=[[units,members,ac,appliances]]

    data=scaler.transform(data)

    prediction=model.predict(data)

    return prediction[0]