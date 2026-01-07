# 🛰️ Satellite Imagery-Based Property Valuation

## Overview

This project builds a **multimodal property valuation system** that predicts house prices by combining traditional tabular real-estate features with **satellite imagery**.  
The motivation is to capture visual and environmental context—such as neighborhood layout, greenery, proximity to water, and road density—that is not fully represented in structured housing data.

A convolutional neural network (CNN) is used to extract high-level visual features from satellite images, which are then fused with tabular attributes to improve price prediction accuracy.

---

## Objectives

- Predict residential property prices using a **multimodal regression pipeline**
- Programmatically fetch satellite images using **latitude–longitude coordinates**
- Extract visual embeddings using a **pretrained CNN**
- Fuse tabular and image features for model training
- Compare **Tabular-only vs Multimodal** model performance
- Provide **model explainability** using Grad-CAM visualizations

---

## Dataset

### Tabular Data
- Source: Kaggle House Sales Dataset  
- Files:
  - `train(1).xlsx`
  - `test2.xlsx`

Key features include:
- `price` (target variable)
- `bedrooms`, `bathrooms`
- `sqft_living`, `sqft_lot`
- `condition`, `grade`
- `view`, `waterfront`
- `lat`, `long`

### Visual Data
- Satellite images fetched using the **Mapbox Static Images API**
- Images downloaded at **zoom level 16**
- Each image corresponds to one property location

> ⚠️ **Mapbox access tokens are not included in the repository** and must be provided locally via environment variables.

---

## Project Structure

# 🛰️ Satellite Imagery-Based Property Valuation

## Overview

This project builds a **multimodal property valuation system** that predicts house prices by combining traditional tabular real-estate features with **satellite imagery**.  
The motivation is to capture visual and environmental context—such as neighborhood layout, greenery, proximity to water, and road density—that is not fully represented in structured housing data.

A convolutional neural network (CNN) is used to extract high-level visual features from satellite images, which are then fused with tabular attributes to improve price prediction accuracy.

---

## Objectives

- Predict residential property prices using a **multimodal regression pipeline**
- Programmatically fetch satellite images using **latitude–longitude coordinates**
- Extract visual embeddings using a **pretrained CNN**
- Fuse tabular and image features for model training
- Compare **Tabular-only vs Multimodal** model performance
- Provide **model explainability** using Grad-CAM visualizations

---

## Dataset

### Tabular Data
- Source: Kaggle House Sales Dataset  
- Files:
  - `train(1).xlsx`
  - `test2.xlsx`

Key features include:
- `price` (target variable)
- `bedrooms`, `bathrooms`
- `sqft_living`, `sqft_lot`
- `condition`, `grade`
- `view`, `waterfront`
- `lat`, `long`

### Visual Data
- Satellite images fetched using the **Mapbox Static Images API**
- Images downloaded at **zoom level 16**
- Each image corresponds to one property location

> ⚠️ **Mapbox access tokens are not included in the repository** and must be provided locally via environment variables.

---

## Project Structure

Satellite_Property_Valuation/
│
├── data/
│ ├── raw/
│ │ ├── train(1).xlsx
│ │ └── test2.xlsx
│ └── processed/
│ ├── train_clean.csv
│ └── test_clean.csv
│
├── images/
│ └── zoom_16/ # Satellite images (not pushed to GitHub)
│
├── features/
│ └── image_embeddings.npy # Generated image embeddings (not pushed)
│
├── data_fetcher.py
├── preprocessing.ipynb
├── eda.ipynb
├── model_training.ipynb
├── multimodal_model.ipynb
├── gradcam_visualization.ipynb
│
├── submission.csv
├── report.pdf
├── requirements.txt
├── .gitignore
└── README.md

---

## Installation & Setup

### 1. Clone the Repository
(in bash)
git clone https://github.com/Msuda-15/satellite-property-valuation.git
cd satellite-property-valuation

### 2. Create a Virtual Environment 
python -m venv venv
venv\Scripts\activate   # Windows

### 3. Install Dependencies
pip install -r requirements.txt

## Mapbox API Configuration
This project uses the Mapbox Static Images API to download satellite images based on latitude and longitude coordinates.
### Steps:
Create a Mapbox account
Generate an access token
Set the token as an environment variable
#### Windows (PowerShell):
setx MAPBOX_TOKEN "your_mapbox_token_here"
The token is accessed in code using:
os.getenv("MAPBOX_TOKEN")

⚠️ The Mapbox token is not included in the repository for security reasons.

## Running the Pipeline
### 1. Download Satellite Images
python data_fetcher.py
#### This script:
Reads latitude and longitude from the dataset
Downloads satellite images at zoom level 16
Skips images that are already downloaded

### 2. Data Preprocessing
#### Run the notebook:
preprocessing.ipynb

#### This notebook:
Cleans tabular data
Handles missing values
Applies feature scaling
Saves processed CSV files

### 3. Exploratory Data Analysis (EDA)

#### Run:
eda.ipynb

#### Includes:
Price distribution analysis
Sample satellite image visualization
Initial insights into location-based price variation

### 4. Image Feature Extraction & Model Training
#### Run:
model_training.ipynb
multimodal_model.ipynb

#### Steps performed:
Extract image embeddings using ResNet-18
Train a tabular regression model
Train a multimodal regression model
Compare model performance metrics

### 5. Model Explainability (Grad-CAM)
#### Run:
gradcam_visualization.ipynb

This generates Grad-CAM heatmaps highlighting the regions in satellite images that most influenced the model’s price predictions.

## Results
Model Type	RMSE (log price)	R² Score
Tabular Only	~0.17	~0.90
Multimodal (Tabular + Image)	~0.18	~0.89

While the multimodal model did not significantly outperform the tabular model in this setup, Grad-CAM visualizations indicate that environmental context such as proximity to water and neighborhood layout contributes meaningfully to predictions.

## Notes on Large Files
### Large generated artifacts such as:
Satellite images
Image embedding files (image_embeddings.csv, .npy)
are intentionally excluded from version control to comply with GitHub file size limits.
These files can be regenerated using the provided scripts.

### Tech Stack
Python, Pandas, NumPy
PyTorch, torchvision
Scikit-learn
Mapbox Static Images API
Matplotlib, Seaborn, PIL


