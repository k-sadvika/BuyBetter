# BuyBetter — Testing Documentation

## 1. Introduction

This document describes the basic testing performed for BuyBetter.

The project includes test scripts to check product lookup, ingredient analysis, nutrition analysis and product comparison functionality.

## 2. Testing Files

The project contains two test scripts:

| Test File | Purpose |
|---|---|
| `test_product_lookup.py` | Tests product retrieval using a barcode |
| `test_analysis.py` | Tests ingredient analysis, nutrition analysis and product comparison |

## 3. Product Lookup Testing

**File:** `test_product_lookup.py`

This script checks whether the application can retrieve product information using a sample barcode.

The test covers:

- Sending a product lookup request.
- Receiving the API response.
- Checking whether product information is retrieved successfully.
- Handling unsuccessful lookup responses.

Product lookup depends on the availability of the product record in Open Food Facts.

## 4. Analysis Testing

**File:** `test_analysis.py`

This script checks the supporting analysis modules using sample product information.

### 4.1 Ingredient Analysis

Checks the ingredient analyser's ability to:

- Process an ingredient list.
- Identify recognised ingredients.
- Classify ingredients.
- Identify recognised additives and sugar indicators.
- Identify salt-related ingredients.
- Detect recognised allergen information.

### 4.2 Nutrition Analysis

Checks the nutrition analyser's ability to:

- Process available nutritional values.
- Apply configured screening thresholds.
- Identify missing or invalid values.

### 4.3 Product Comparison

Checks whether the comparison module can:

- Process two product records.
- Compare ingredient counts.
- Identify common ingredients.
- Identify differing ingredients.
- Retrieve available nutritional information.

## 5. How to Run the Tests

Open the VS Code terminal from the BuyBetter project folder.

Activate the virtual environment:

```bash
venv\Scripts\activate
```

Run the product lookup test:

```bash
python test_product_lookup.py
```

Run the analysis test:

```bash
python test_analysis.py
```

## 6. Testing Limitations

- These scripts provide basic functional checks.
- Product lookup tests depend on an active internet connection and Open Food Facts API availability.
- API results may vary depending on product-data availability.
- The scripts do not represent comprehensive automated test coverage.
- The Streamlit interface requires separate manual testing.

## 7. Conclusion

The included test scripts provide basic checks for the main supporting modules of BuyBetter.

Further testing can improve reliability, expand edge-case coverage and verify the application under different product-data conditions.