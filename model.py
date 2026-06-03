def predict_health(glucose, haemoglobin, cholesterol):
    if glucose>140:
        return "High Risk of Diabetes"
    elif cholesterol > 240:
        return "High Risk of Heart Disease"
    elif haemoglobin < 12:
        return "Risk of Anemia"
    else:
        return "Healthy"