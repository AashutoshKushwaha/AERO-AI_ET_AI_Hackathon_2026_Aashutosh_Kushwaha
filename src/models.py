import pandas as pd
import numpy as np
from catboost import CatBoostRegressor
import shap

class AttributionEngine:
    def __init__(self):
        self.model = CatBoostRegressor(iterations=150, learning_rate=0.1, verbose=0, allow_writing_files=False)
        self.features = ['traffic_density', 'industrial_activity', 'biomass_burning', 'wind_speed', 'temp']

    def train(self, df: pd.DataFrame):
        X = df[self.features]
        y = df['AQI']
        self.model.fit(X, y)

    def attribute_source(self, row: pd.Series) -> dict:
        """Uses SHAP values to explain the precise mathematical contribution of each pollution source."""
        explainer = shap.TreeExplainer(self.model)
        shap_values = explainer.shap_values(row[self.features].to_frame().T)
        
        vals = np.maximum(0, shap_values[0]) # Focus on positive pollution drivers
        total = np.sum(vals) + 1e-5
        
        return {
            'Vehicular Emissions': round((vals[0]/total)*100, 1),
            'Industrial Stacks': round((vals[1]/total)*100, 1),
            'Biomass/Waste Burning': round((vals[2]/total)*100, 1),
            'Meteorological Stagnation': round(((vals[3]+vals[4])/total)*100, 1)
        }

class ForecastEngine:
    @staticmethod
    def predict_48h(current_aqi: float, wind_speed: float) -> list:
        """Simulates atmospheric dispersion forecasting."""
        decay_factor = np.exp(-0.05 * wind_speed)
        trend = np.random.normal(0, 5, 48)
        
        forecast = [current_aqi]
        for i in range(1, 48):
            next_val = (forecast[-1] * 0.95 * decay_factor) + (current_aqi * 0.05) + trend[i]
            forecast.append(max(30, min(500, next_val)))
            
        return forecast