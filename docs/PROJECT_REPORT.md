# BuyBetter
## Project Report

### 1. Introduction

BuyBetter is a Python-based web application developed to improve transparency around packaged-food products.

Food packaging contains information about ingredients, nutritional values and allergens. However, understanding ingredient names, identifying additives and comparing nutritional information across products can be difficult for consumers.

BuyBetter addresses this problem by retrieving product information from the Open Food Facts database and presenting it through an interactive application.

The application provides product search, ingredient analysis, nutrition analysis, product-data validation and product comparison.

### 2. Problem Statement

Consumers often find it difficult to interpret packaged-food labels.

Some of the common challenges include:

- Difficulty understanding unfamiliar ingredient names.
- Difficulty recognising additives and their functions.
- Identifying ingredients associated with added sugars and salt.
- Understanding available nutritional information.
- Comparing ingredient lists across different products.
- Dealing with incomplete product information.

BuyBetter aims to make this information easier to examine through a single application.

### 3. Project Objectives

The main objectives are:

1. Develop an interactive application for searching packaged-food products.
2. Retrieve product information using product names and barcodes.
3. Analyse and classify recognised ingredients.
4. Identify recognised allergens, added-sugar indicators and salt-related ingredients.
5. Examine available nutritional values using configured screening indicators.
6. Validate product-data availability and identify missing information.
7. Allow users to compare two products based on ingredients and nutritional information.

### 4. Proposed Solution

BuyBetter uses the Open Food Facts API as its product-data source.

The retrieved information is processed through separate Python modules responsible for product lookup, ingredient analysis, nutrition analysis, data validation and product comparison.

The results are displayed through a Streamlit interface.

The application has two main sections:

- **Analyse a Product:** Allows users to search for a product and examine its ingredient information, nutritional values and data completeness.
- **Compare Products:** Allows users to examine two products side by side, including their ingredient lists and available nutritional values.

### 5. System Architecture

The application follows a modular structure.

**Application flow:**

1. The user searches for a product using its name or barcode.
2. The application sends a request to the Open Food Facts API.
3. The retrieved product information is standardised.
4. The relevant analysis modules process the available information.
5. Results are displayed through the Streamlit interface.

**Main modules:**

| Module | Responsibility |
|---|---|
| `app.py` | Main application and user interface |
| `product_lookup.py` | Product search and API communication |
| `ingredient_analyzer.py` | Ingredient identification and classification |
| `nutrition_analyzer.py` | Nutritional analysis and screening indicators |
| `data_validator.py` | Product-data validation and completeness checks |
| `product_comparator.py` | Comparison of two products |

### 6. Implementation Details

#### 6.1 Product Lookup

The application retrieves product information from the Open Food Facts API.

Users can search using:

- Product name
- Barcode

Available information includes product name, brand, quantity, ingredient list, nutritional values, allergen information and product image.

#### 6.2 Ingredient Analysis

The ingredient analyser processes the retrieved ingredient list.

Its functionality includes:

- Splitting ingredient lists into individual ingredients.
- Matching ingredients against an internal ingredient database.
- Classifying recognised ingredients into categories.
- Recognising available INS additive codes.
- Identifying nested ingredients within compound ingredients.
- Detecting recognised allergen keywords.
- Identifying ingredients associated with added sugars.
- Identifying salt-related ingredients.
- Collecting recognised additives.

The application displays total, identified and unidentified ingredient counts along with an ingredient-by-ingredient breakdown.

#### 6.3 Nutrition Analysis

The nutrition analyser examines available nutritional information per 100 g.

The parameters include:

- Calories
- Protein
- Total sugar
- Saturated fat
- Sodium

The application applies configured thresholds to identify selected nutritional observations, including high sugar, high saturated fat, high sodium and low protein.

Missing or invalid nutritional values are handled separately.

#### 6.4 Product Data Validation

The data validator checks the availability of essential product information.

It identifies missing product details and nutritional values and provides warnings where information is incomplete.

An information-completeness percentage indicates the availability of expected information.

This percentage does not represent the accuracy of the product data.

#### 6.5 Product Comparison

The comparison module allows users to compare two products.

The comparison covers:

- Product names and brands.
- Total ingredient counts.
- Common ingredients.
- Differing ingredients.
- Available nutritional values per 100 g.

Unavailable nutritional values are displayed as unavailable rather than estimated.

The comparison presents information without assigning an overall health score or declaring a winning product.

### 7. Technologies Used

| Technology | Application |
|---|---|
| Python | Core application development |
| Streamlit | Interactive user interface |
| Open Food Facts API | Product-data retrieval |
| Requests | HTTP communication |
| Pandas | Data handling |
| NumPy | Numerical operations |
| Scikit-learn | Included project dependency |
| Plotly | Included project dependency |

### 8. Testing

The project includes separate test scripts for lookup and analysis functionality.

**`test_product_lookup.py`**
- Tests product retrieval using a sample barcode.
- Checks the product lookup response.

**`test_analysis.py`**
- Tests ingredient analysis.
- Tests nutrition analysis.
- Tests product comparison.

These scripts provide basic functional checks for the supporting modules.

### 9. Limitations

- Product information depends on Open Food Facts database coverage.
- Some products may contain incomplete ingredient or nutritional information.
- Ingredient recognition is limited to the internal ingredient database and configured recognition rules.
- Some ingredients may remain unidentified.
- Allergen identification depends on available product information and recognised keywords.
- Nutritional screening indicators are preliminary observations and are not medical advice.
- The application does not independently verify manufacturer-provided information.

### 10. Future Scope

Possible improvements include:

- Expanding the internal ingredient database.
- Improving ingredient and allergen recognition.
- Increasing product-data coverage.
- Expanding automated test coverage.
- Deploying the application online.

### 11. Conclusion

BuyBetter demonstrates how Python, API integration and data-processing techniques can be combined to develop an interactive packaged-food transparency application.

By bringing together product lookup, ingredient analysis, nutrition analysis, data validation and product comparison, the application helps users examine available product information in a more structured and accessible way.

The project also highlights the importance of data completeness and transparent handling of missing information when developing consumer-facing applications.

---

**Project:** BuyBetter  
**Category:** Python | Data Analysis | API Integration | Streamlit  
**Data Source:** Open Food Facts