# BuyBetter

**Know what you buy. Understand what's inside your food.**

BuyBetter is a Python-based food product transparency application that helps consumers understand packaged food products through ingredient analysis, nutritional information, data completeness checks, and product comparison.

The application uses product information from the Open Food Facts database and presents it in an accessible format.

## Features

### 1. Product Search
- Search for packaged food products by product name or barcode.
- View product details, including brand, product name, quantity, and barcode.
- Retrieve available product information from Open Food Facts.

### 2. Ingredient Analysis
- Analyse ingredients individually.
- Identify recognised ingredients using an internal ingredient database.
- Categorise ingredients based on their properties.
- Recognise INS additive codes.
- Analyse nested ingredients and sub-ingredients where available.
- Identify potential allergens and allergen-related keywords.
- Highlight added-sugar indicators and salt-related ingredients.
- Identify recognised food additives.

### 3. Nutrition Analysis
Display available nutritional information, including:
- Energy
- Protein
- Carbohydrates
- Total sugars
- Total fat
- Saturated fat
- Fibre
- Sodium

The application also highlights selected nutritional observations, including:
- High sugar
- High saturated fat
- High sodium
- Low protein

These observations are based on configured screening thresholds and are intended for general information, not medical or dietary advice.

### 4. Data Completeness
- Check the availability of important product information.
- Identify missing product details, ingredients, and nutritional values.
- Display a data completeness percentage.

The completeness percentage indicates how much information is available. It does not guarantee that the information is accurate or complete.

### 5. Product Comparison
- Compare two packaged food products, including products from different brands.
- Display product names and brand names.
- Compare ingredient counts and ingredient lists.
- Identify common and differing ingredients where recognised.
- Compare available nutritional values.
- Display unavailable information as **Not available** rather than estimating or assuming values.

The comparison does not assign health scores, declare winners, or rank products.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | User interface |
| Open Food Facts API | Product information source |
| Requests | API communication |
| Pandas | Data handling |
| NumPy | Numerical operations |
| Scikit-learn | Included dependency |
| Plotly | Included dependency for visualisation |

## Project Structure

```text
BuyBetter/
│
├── .streamlit/
│   └── config.toml
│
├── data/
│
├── docs/
│   ├── PROJECT_REPORT.md
│   └── TESTING.md
│
├── screenshots/
│   ├── BuyBetter_Homepage.png
│   ├── Product_search_results.png
│   ├── Product_overview_with_brand_and_barcode.png
│   ├── Data_Completeness.png
│   ├── Ingredient_By_Ingredient_Breakdown.png
│   ├── Nutrition_Observations_and_Allergens.png
│   ├── Ingredient_Comparison.png
│   ├── Product_Comparison.png
│   └── Nutrition_Comparison.png
│
├── services/
│   ├── product_lookup.py
│   ├── ingredient_analyzer.py
│   ├── nutrition_analyzer.py
│   ├── data_validator.py
│   ├── product_comparator.py
│   └── test_product_lookup.py
│
├── .gitignore
├── app.py
├── README.md
├── requirements.txt
└── test_analysis.py
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/k-sadvika/BuyBetter.git
```

### 2. Navigate to the Project Directory

```bash
cd BuyBetter
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open in your default browser.

## Running the Tests

The project includes scripts for testing product lookup and analysis functionality.

### Product Lookup Test

Run the following commands from the project root directory in Windows PowerShell:

```powershell
$env:PYTHONPATH="."
python services/test_product_lookup.py
```

### Analysis Test

```bash
python test_analysis.py
```

For additional testing information, refer to [TESTING.md](docs/TESTING.md).

## Data Source

BuyBetter retrieves packaged food product information from the **Open Food Facts** database.

Open Food Facts is an open database of food products containing information such as ingredients, nutritional values, brands, and allergens.

Product information availability varies depending on the data submitted for each product.

## Limitations

- Product information depends on the availability and quality of data in Open Food Facts.
- Some products may have incomplete ingredient or nutritional information.
- Ingredient recognition depends on the application's internal database and recognition logic.
- Differences in ingredient naming and formatting may affect ingredient matching.
- Nutritional observations use predefined screening thresholds and should not be treated as medical advice.
- The data completeness percentage measures information availability, not data accuracy.

## Future Enhancements

- Expand the internal ingredient database.
- Improve ingredient recognition and matching.
- Improve handling of different ingredient naming formats.
- Increase product data coverage.
- Expand automated testing.
- Explore application deployment.

## Documentation

Additional project documentation is available in the `docs/` directory:

- [Project Report](docs/PROJECT_REPORT.md)
- [Testing Documentation](docs/TESTING.md)

## Application Screenshots

### 1. Homepage

![BuyBetter Homepage](screenshots/BuyBetter_Homepage.png)

### 2. Product Search Results

![Product Search Results](screenshots/Product_search_results.png)

### 3. Product Overview

![Product Overview](screenshots/Product_overview_with_brand_and_barcode.png)

### 4. Data Completeness

![Data Completeness](screenshots/Data_Completeness.png)

### 5. Ingredient Analysis

![Ingredient Breakdown](screenshots/Ingredient_By_Ingredient_Breakdown.png)

### 6. Nutrition Observations and Allergen Information

![Nutrition and Allergens](screenshots/Nutrition_Observations_and_Allergens.png)

### 7. Ingredient Comparison

![Ingredient Comparison](screenshots/Ingredient_Comparison.png)

### 8. Product Comparison

![Product Comparison](screenshots/Product_Comparison.png)

### 9. Nutritional Comparison

![Nutritional Comparison](screenshots/Nutrition_Comparison.png)

## Acknowledgements

- [Open Food Facts](https://world.openfoodfacts.org/) for providing the product database and API.
- The open-source Python community and the developers of the libraries used in this project.