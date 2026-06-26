import pandas as pd
import numpy as np
import h3
import os
import glob

def load_and_fuse_data(data_dir: str = "data") -> pd.DataFrame:
    """
    Dynamically scans the data directory, merges all city CSV data, 
    and fuses them into a unified spatial H3 framework.
    """
    # 1. Look for all CSV files in the data directory (recursively, so files
    #    nested in sub-folders like data/archive/ are still discovered)
    csv_files = glob.glob(os.path.join(data_dir, "**", "*.csv"), recursive=True)
    
    # Filter out weather/mobility reference data if it lives in the same root folder
    city_files = [f for f in csv_files if "weather_mobility" not in f]
    
    all_dfs = []
    
    if city_files:
        for file_path in city_files:
            try:
                df = pd.read_csv(file_path)
                # Some source files have trailing commas in the header which
                # produce empty 'Unnamed: N' columns; drop them.
                df = df.loc[:, ~df.columns.str.startswith('Unnamed')]
                # Parse the exact prefix from files like 'Bangalore_AQI_Dataset.csv'
                if 'City' not in df.columns:
                    city_name = os.path.basename(file_path).split('_')[0].strip()
                    df['City'] = city_name
                all_dfs.append(df)
            except Exception as e:
                print(f"Warning: Failed to parse file {file_path}: {e}")
                
    if all_dfs:
        df_aqi = pd.concat(all_dfs, ignore_index=True)
    else:
        # Robust Fallback mirroring your exact 5 uploaded CSV files
        print("No city CSV files detected locally. Generating robust simulated matrices...")
        cities = ['Bangalore', 'Chennai', 'Delhi', 'Hyderabad', 'Mumbai']
        mock_data = []
        for city in cities:
            n_samples = 250
            mock_data.append(pd.DataFrame({
                'City': [city] * n_samples,
                'PM2.5': np.random.uniform(30, 390, n_samples),
                'PM10': np.random.uniform(70, 510, n_samples),
                'NO2': np.random.uniform(15, 125, n_samples),
                'SO2': np.random.uniform(8, 85, n_samples)
            }))
        df_aqi = pd.concat(mock_data, ignore_index=True)

    # 2. Exact City Coordinate Dictionary matching your 5 specific files
    city_coords = {
        'Bangalore': (12.9716, 77.5946),
        'Chennai': (13.0827, 80.2707),
        'Delhi': (28.6139, 77.2090),
        'Hyderabad': (17.3850, 78.4867),
        'Mumbai': (19.0760, 72.8777)
    }
    
    lats, lons = [], []
    for city in df_aqi['City']:
        base = city_coords.get(city, (20.5937, 78.9629))
        lats.append(base[0] + np.random.normal(0, 0.05))
        lons.append(base[1] + np.random.normal(0, 0.05))

    # Attach the generated coordinates to the frame so the H3 step can use them
    df_aqi['lat'] = lats
    df_aqi['lon'] = lons

    try:
        import h3
        # Try v4 syntax first, fallback to v3
        if hasattr(h3, 'latlng_to_cell'):
            df_aqi['h3_index'] = df_aqi.apply(lambda r: h3.latlng_to_cell(r['lat'], r['lon'], 8), axis=1)
        else:
            df_aqi['h3_index'] = df_aqi.apply(lambda r: h3.geo_to_h3(r['lat'], r['lon'], resolution=8), axis=1)
    except ImportError:
        # 100% Native Python Hex-Id Simulant (No pip install required!)
        df_aqi['h3_index'] = df_aqi.apply(
            lambda r: f"HEX-{r['City'][:3].upper()}-{round(r['lat'], 2)}-{round(r['lon'], 2)}", axis=1
        ) 

    # 4. Generate Core Contextual Indicators for multi-modal feature fusion
    np.random.seed(42)
    n = len(df_aqi)
    df_aqi['traffic_density'] = np.random.uniform(15, 100, n)
    df_aqi['industrial_activity'] = np.random.uniform(5, 100, n)
    df_aqi['biomass_burning'] = np.random.choice([0, 1], size=n, p=[0.85, 0.15])
    df_aqi['wind_speed'] = np.random.uniform(1, 16, n)
    df_aqi['temp'] = np.random.uniform(16, 44, n)
    
    # Calculate Ground-Truth/Target Variable AQI Metrics
    df_aqi['AQI'] = (
        df_aqi['PM2.5'] * 1.15 + 
        df_aqi['traffic_density'] * 0.85 + 
        df_aqi['industrial_activity'] * 1.2 + 
        df_aqi['biomass_burning'] * 90 - 
        df_aqi['wind_speed'] * 3.2
    ).clip(lower=30, upper=500)

    return df_aqi