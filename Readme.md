# BuyBetter

### Know what you buy. Understand what's inside your food.

BuyBetter is a Python-based web application that helps consumers explore packaged-food products through ingredient analysis, nutrition analysis, data validation, and product comparison.

It retrieves product information from the Open Food Facts database and processes the available data to make ingredient details and nutritional information easier to understand.

The project focuses on improving food-label transparency by helping users examine what goes into packaged products rather than relying only on the information presented on the front of a package.

---

## Features

### 1. Product Search

Users can search for packaged-food products using:

- Product name
- Barcode

The application retrieves available product information, including:

- Product name
- Brand
- Quantity
- Barcode
- Product image
- Ingredient list
- Nutritional information
- Allergen information

### 2. Ingredient Analysis

BuyBetter analyses the ingredient list and provides an ingredient-by-ingredient breakdown.

Its functionality includes:

- **Ingredient identification:** Matches recognised ingredients against an internal ingredient database.
- **Ingredient classification:** Groups recognised ingredients into categories such as preservatives, emulsifiers, sweeteners, flavouring agents, vegetable oils and other ingredient categories.
- **INS code recognition:** Identifies recognised additives using their International Numbering System (INS) codes.
- **Sub-ingredient analysis:** Identifies and displays ingredients within compound ingredients.
- **Allergen identification:** Highlights recognised allergen information from ingredient names and keywords.
- **Added-sugar indicators:** Identifies listed ingredients associated with added sugars.
- **Salt-related ingredients:** Identifies recognised salt-related ingredients.
- **Additive identification:** Lists recognised ingredients categorised as additives.

The application also displays:
- Total ingredient count
- Number of identified ingredients
- Number of unidentified ingredients
- Ingredient categories and relevant flags

### 3. Nutrition Analysis

The application examines available nutritional information per 100 g.

Nutritional parameters include:

- Calories
- Protein
- Carbohydrates
- Total sugar
- Total fat
- Saturated fat
- Fibre
- Sodium

It also applies preliminary screening indicators using configured thresholds to flag selected nutritional values, including:

- High sugar
- High saturated fat
- High sodium
- Low protein

Missing or invalid nutritional values are handled separately rather than being estimated.

### 4. Product Data Validation

BuyBetter checks the availability of important product information.

The validation process includes:

- Product name availability
- Brand availability
- Quantity availability
- Ingredient-list availability
- Nutritional information availability
- Allergen information warnings
- Identification of missing nutritional values

An information-completeness percentage indicates how much of the expected information is available.

This percentage measures data availability, not the accuracy or quality of the product.

### 5. Product Comparison

Users can compare two packaged-food products.

The comparison includes:

- Product names and brands
- Total ingredient counts
- Ingredient lists
- Common ingredients
- Differing ingredients
- Available nutritional values per 100 g

When nutritional information is missing, the application displays it as unavailable instead of estimating or inventing a value.

The comparison is intended to present product information clearly, without assigning health scores or declaring an overall winner.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| Open Food Facts API | Product information retrieval |
| Requests | API communication |
| Pandas | Data handling |
| NumPy | Numerical operations |
| Scikit-learn | Machine-learning library included in the project dependencies |
| Plotly | Data visualisation library included in the project dependencies |

---

## Project Structure

The main application and supporting modules are organised as follows:

```text
BuyBetter/
│
├── app.py
├── requirements.txt
│
├── services/
│   ├── product_lookup.py
│   ├── ingredient_analyzer.py
│   ├── nutrition_analyzer.py
│   ├── data_validator.py
│   └── product_comparator.py
│
├── test_product_lookup.py
└── test_analysis.py
```

**Module responsibilities:**

- `app.py` — Main Streamlit application and user interface.
- `product_lookup.py` — Retrieves product information from Open Food Facts.
- `ingredient_analyzer.py` — Identifies, classifies and analyses ingredients.
- `nutrition_analyzer.py` — Examines nutritional values and applies screening indicators.
- `data_validator.py` — Checks product-data availability and completeness.
- `product_comparator.py` — Handles product comparison.
- `test_product_lookup.py` — Tests product lookup functionality.
- `test_analysis.py` — Tests ingredient analysis, nutrition analysis and product comparison.

---

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/BuyBetter.git
cd BuyBetter
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
streamlit run app.py
```

The application will open in your default web browser.

---

## Data Source

BuyBetter uses the **Open Food Facts API** to retrieve packaged-food product information.

Product-data availability depends on the records maintained in the Open Food Facts database. Consequently, some products may have incomplete ingredient lists, nutritional values or allergen information.

---

## Limitations

- Product information depends on the availability and quality of Open Food Facts records.
- Ingredient identification is limited to the application's internal ingredient database and recognition rules.
- Unrecognised ingredients may be classified as unidentified.
- Allergen identification depends on the available product information and recognised ingredient keywords.
- Nutrition screening indicators use configured thresholds and should not be treated as medical or dietary advice.
- The application does not independently verify manufacturer-provided product information.
- Information completeness does not guarantee information accuracy.

---

## Future Enhancements

Potential improvements include:

- Expanding the ingredient database.
- Improving ingredient and allergen recognition.
- Increasing product-data coverage.
- Expanding automated test coverage.
- Deploying the application online.

---

## Acknowledgements

- **Open Food Facts** — Open product database and API.
- **Streamlit** — Framework for building the web application.

---

**BuyBetter is an educational project focused on packaged-food transparency and helping consumers make more informed observations about the products they purchase.**