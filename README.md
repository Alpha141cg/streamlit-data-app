# Biscayne Bay Water Quality Dashboard

An interactive data visualization app built with Streamlit that explores water quality data collected from Biscayne Bay, Florida.

---

## Dataset

The app uses a CSV file containing sensor readings from Biscayne Bay including temperature, dissolved oxygen, salinity, pH, turbidity, and GPS coordinates.

---

## How to Run

1. Install dependencies:
```
pip install -r requirements.txt
```

2. Add your API keys to a `.env` file:
```
NASA_API_KEY=your_key_here
```

3. Run the app:
```
streamlit run dashboard.py
```

---

## App Sections

| Tab | Description |
|-----|-------------|
| Overview | Raw data table and descriptive statistics |
| 2D Plots | Line and scatter charts with interactive color filter |
| 3D Plots | Spatial depth map with slider filter |
| NASA APOD | Astronomy picture of the day from NASA API |

---

## User Instructions

- Use the **color dropdown** in the 2D Plots tab to highlight different water quality variables
- Use the **depth slider** in the 3D Plots tab to filter by water column depth
- The NASA tab pulls live data from the NASA API each time the app loads

---

## Tech

- Python
- Streamlit
- Plotly
- Pandas
- NASA APOD API