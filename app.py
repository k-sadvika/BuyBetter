import re
import streamlit as st

from services.product_lookup import (
    search_products_by_name,
    get_product_by_barcode
)
from services.ingredient_analyzer import analyze_ingredients
from services.nutrition_analyzer import analyze_nutrition
from services.product_comparator import compare_products
from services.data_validator import validate_product


# PAGE CONFIG
st.set_page_config(
    page_title="BuyBetter",
    page_icon="B",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# SESSION STATE
defaults = {
    "search_results": [],
    "selected_product": None,
    "search_message": "",
    "compare_search_results": [],
    "compare_products": [],
    "compare_search_message": ""
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# DESIGN
st.markdown("""
<style>
.stApp {
    background: #000000;
    color: #ffffff;
}

[data-testid="stHeader"] {
    background: #000000;
}

.block-container {
    max-width: 1100px;
    padding: 3rem 2rem 2rem;
}

.brand {
    font-size: 22px;
    font-weight: 700;
    letter-spacing: -1px;
    line-height: 1.4;
    margin: 0;
}

.brand-divider {
    border-top: 1px solid #333333;
    margin: 8px 0 38px;
}

.hero {
    text-align: center;
    margin: 0 auto 24px;
}

.hero h1 {
margin-block-end: -12px !important;
    color: #ffffff;
    font-size: 52px;
    line-height: 1.05;
    letter-spacing: -2px;
    margin: 0 0 0px;
}

.hero h2 {
    color: #cccccc;
    font-size: 21px;
    font-weight: 400;
    position: relative;
top: -12px;
margin: 0 0 4px;
}

.hero p {
    color: #888888;
    font-size: 14px;
    margin: 0;
    position: relative;
    top: -22px;
}
div[data-testid="stMarkdown"]:has(.hero) {
    margin-top: -15px;
    margin-bottom: -15px;
}

.section-title {
    font-size: 25px;
    font-weight: 600;
    margin: 0 0 3px;
}

.section-description {
    color: #999999;
    font-size: 14px;
    margin: 0 0 12px;
}

/* SEARCH INPUTS */
div[data-testid="stTextInput"] input {
    background: #111111 !important;
    color: #ffffff !important;
    border: 1px solid #777777 !important;
}

div[data-testid="stTextInput"] input::placeholder {
    color: #aaaaaa !important;
    opacity: 1 !important;
}

/* SEARCH BUTTONS */
div[data-testid="stButton"] button {
    background: #ffffff !important;
    color: #000000 !important;
    border: 1px solid #ffffff !important;
    font-weight: 600 !important;
    width: 180px !important;
    min-height: 44px !important;
}

div[data-testid="stButton"] button p {
    color: #000000 !important;
}
div[data-testid="stFormSubmitButton"] button {
    background: #ffffff !important;
    color: #000000 !important;
    border: 1px solid #ffffff !important;
    font-weight: 600 !important;
}

div[data-testid="stFormSubmitButton"] button p {
    color: #000000 !important;
}

div[data-testid="stFormSubmitButton"] button:hover {
    background: #cccccc !important;
    color: #000000 !important;
}

div[data-testid="stFormSubmitButton"] button:hover p {
    color: #000000 !important;
}
div[data-testid="stAlert"] p {
    color: #333333 !important;
}
div[data-testid="stTabs"] button {
    color: #cccccc;
}

div[data-testid="stTabs"] button[aria-selected="true"] {
    color: #ffffff;
}

div[data-testid="stForm"] {
    border: 1px solid #333333;
    padding: 12px;
    background: #080808;
}

.metric-card {
    background: #111111;
    border: 1px solid #333333;
    padding: 15px;
    border-radius: 5px;
    min-height: 85px;
    margin-bottom: 10px;
}

.metric-label {
    color: #999999;
    font-size: 12px;
}

.metric-value {
    color: #ffffff;
    font-size: 23px;
    font-weight: 600;
    margin-top: 6px;
}

.footer {
    border-top: 1px solid #333333;
    margin-top: 45px;
    padding-top: 16px;
    text-align: center;
    color: #888888;
    font-size: 12px;
}

h1, h2, h3, h4, p, label {
    color: #ffffff;
}

hr {
    border-color: #333333;
}
div[data-testid="stToolbar"] {
    display: none !important;
}
</style>
""", unsafe_allow_html=True)

# HEADER
st.markdown("""
<div style="
    color: #ffffff;
    font-family: Arial, sans-serif;
    font-size: 40px;
    font-weight: 700;
    letter-spacing: -1.5px;
    line-height: 1.2;
    margin: 0;
    padding: 0;
">
    BuyBetter.
</div>

<div style="
    border-top: 1px solid #333333;
    margin-top: 12px;
    margin-bottom: 15px;
"></div>
""", unsafe_allow_html=True)
# HERO SECTION
st.markdown("""
<div class="hero">
    <h1>Know what you buy.</h1>
    <h2>Understand what's inside your food.</h2>
</div>
""", unsafe_allow_html=True)
tab_analyse, tab_compare = st.tabs([
    "Analyse a Product",
    "Compare Products"
])

with tab_analyse:
    # SEARCH SECTION
    st.markdown(
        '<div class="section-title">Explore a product</div>',
        unsafe_allow_html=True
    )

    # UNIVERSAL PRODUCT SEARCH

    with st.form("universal_product_search"):
        search_col = st.columns([3, 1])[0]

        with search_col:
            search_query = st.text_input(
                "Search",
                placeholder="Search by product name or barcode",
                label_visibility="collapsed"
            )

        search_button = st.form_submit_button("Search Products", width=140)
    if search_button:
        query = search_query.strip()

        if not query:
            st.warning("Enter a product name or barcode.")
        else:
            with st.spinner("Searching for product..."):

                if query.isdigit() and len(query) in (8, 12, 13, 14):
                    result = get_product_by_barcode(query)

                    if result.get("success"):
                        st.session_state.selected_product = result["data"]
                        st.session_state.search_results = []
                        st.session_state.search_message = ""
                    else:
                        st.session_state.selected_product = None
                        st.session_state.search_results = []
                        st.session_state.search_message = result.get(
                            "message", "Product not found."
                        )

                else:
                    result = search_products_by_name(query)

                    if result.get("success"):
                        st.session_state.search_results = result["data"]
                        st.session_state.selected_product = None
                        st.session_state.search_message = ""
                    else:
                        st.session_state.search_results = []
                        st.session_state.selected_product = None
                        st.session_state.search_message = result.get(
                            "message", "No products found."
                        )
    # SEARCH MESSAGES
    if st.session_state.search_message:
        st.warning(st.session_state.search_message)


    # SEARCH RESULTS
    if st.session_state.search_results:
        st.markdown("---")
        st.subheader("Search results")

        products = st.session_state.search_results

        selected_index = st.selectbox(
            "Choose a product",
            range(len(products)),
            format_func=lambda i: (
                f"{products[i].get('name') or 'Unnamed'} | "
                f"{products[i].get('brand') or 'Unknown brand'} | "
                f"{products[i].get('quantity') or ''}"
            )
        )

        st.session_state.selected_product = products[selected_index] 


    # HELPER FUNCTIONS
    def get_value(data, keys):
        for key in keys:
            value = data.get(key)
            if value is not None:
                try:
                    return float(value)
                except (ValueError, TypeError):
                    pass
        return None


    def display_metric(label, value, unit=""):
        text = "Unavailable" if value is None else f"{value:g} {unit}"

        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{text}</div>
        </div>
        """, unsafe_allow_html=True)


    # PRODUCT ANALYSIS
    product = st.session_state.selected_product

    if product:

        st.markdown("---")
        st.header("Product overview")

        image_col, info_col = st.columns([1, 2])

        with image_col:
            if product.get("image"):
                st.image(product["image"], use_container_width=True)
            else:
                st.caption("Product image unavailable.")

        with info_col:
            st.subheader(product.get("name") or "Unnamed product")
            st.write("**Brand:**", product.get("brand") or "Unavailable")
            st.write("**Quantity:**", product.get("quantity") or "Unavailable")
            st.write("**Barcode:**", product.get("barcode") or "Unavailable")
            st.caption("Source: Open Food Facts")

        # DATA COMPLETENESS
        st.markdown("---")
        st.header("Data completeness")

        validation = validate_product(product)
        completeness = validation["completeness_percentage"]

        st.progress(completeness / 100)
        st.write(f"**{completeness}% information completeness**")

        for field in validation["missing_fields"]:
            st.write(f"- Missing: {field}")

        for field in validation["missing_nutrition"]:
            st.write(f"- Missing nutrition: {field}")

        for warning in validation["warnings"]:
            st.caption(warning)

        st.caption(
            "Completeness measures information availability, "
            "not accuracy or independent verification."
        )

        # INGREDIENT ANALYSIS
        st.markdown("---")
        st.header("Ingredient analysis")

        ingredients = product.get("ingredients")

        if ingredients:
            st.write(ingredients)

            analysis = analyze_ingredients(ingredients)
            col1, col2, col3 = st.columns(3)

            col1.metric("Total ingredients", analysis["total_ingredients"])
            col2.metric("Identified", analysis["identified_count"])
            col3.metric("Unidentified", analysis["unidentified_count"])
            st.subheader("Ingredient-by-ingredient breakdown")

            sugar_names = {
                    value.lower().strip()
                    for value in analysis.get("added_sugar_indicators", [])
                }

            def display_ingredient(item, indent=False):
                name = item["name"]
                categories = item.get("categories", [])
                allergens = item.get("allergens", [])
                flags = item.get("flags", [])

                category_text = (
                    ", ".join(categories)
                    if categories
                    else "Unidentified"
                )

                prefix = "↳ " if indent else ""

                if allergens:
                    colour = "🔴"
                    label = "Declared allergen"
                elif name.lower().strip() in sugar_names:
                    colour = "🟠"
                    label = "Added sugar"
                elif flags and "Unidentified" not in flags:
                    colour = "🟠"
                    label = ", ".join(flags)
                else:
                    colour = None
                    label = None

                if colour:
                    st.markdown(
                        f"{prefix}{colour} **{name}** — {category_text} "
                        f"({label})"
                    )
                else:
                    st.markdown(
                        f"{prefix}**{name}** — {category_text}"
                    )

            for item in analysis["ingredient_details"]:
                display_ingredient(item)

                for sub_item in item.get("sub_ingredient_details", []):
                    display_ingredient(sub_item, indent=True)

            col1, col2, col3 = st.columns(3)
            groups = [
                ("Added sugar indicators", "added_sugar_indicators"),
                ("Salt-related ingredients", "salt_related_ingredients"),
                ("Identified additives", "identified_additives")
            ]

            for column, (title, key) in zip(
                [col1, col2, col3], groups
            ):
                with column:
                    st.markdown(f"**{title}**")
                    values = analysis.get(key, [])

                    if values:
                        for value in values:
                            st.write(f"- {value.title()}")
                    else:
                        st.write("None identified")
        nutrition = product.get("nutrition") or {}
        nutrition_values = {
            "Calories": get_value(
                nutrition, ["energy-kcal_100g", "energy-kcal_value"]
            ),
            "Protein": get_value(nutrition, ["proteins_100g"]),
            "Carbohydrates": get_value(nutrition, ["carbohydrates_100g"]),
            "Total sugar": get_value(nutrition, ["sugars_100g"]),
            "Fat": get_value(nutrition, ["fat_100g"]),
            "Saturated fat": get_value(nutrition, ["saturated-fat_100g"]),
            "Fibre": get_value(nutrition, ["fiber_100g"]),
            "Sodium": get_value(nutrition, ["sodium_100g"])
        }

        labels = list(nutrition_values.keys())
        units = ["kcal", "g", "g", "g", "g", "g", "g", "g"]

        for start in range(0, len(labels), 4):
            columns = st.columns(4)

            for column, label, unit in zip(
                columns,
                labels[start:start + 4],
                units[start:start + 4]
            ):
                with column:
                    display_metric(label, nutrition_values[label], unit)

        # NUTRITION OBSERVATIONS
        st.subheader("Nutrition observations")

        required = {
            "calories": nutrition_values["Calories"],
            "protein": nutrition_values["Protein"],
            "total_sugar": nutrition_values["Total sugar"],
            "saturated_fat": nutrition_values["Saturated fat"],
            "sodium": (
                nutrition_values["Sodium"] * 1000
                if nutrition_values["Sodium"] is not None
                else None
            )
        }

        analysis = analyze_nutrition(required)

        if analysis.get("flags"):
            for flag in analysis["flags"]:
                st.warning(flag)

        elif analysis.get("missing_fields"):
            st.info("Insufficient nutrition data to assess all configured flags.")

        else:
            st.info("No configured nutrition flags detected.")

        if analysis.get("missing_fields"):
            missing = ", ".join(
                field.replace("_", " ").title()
                for field in analysis["missing_fields"]
            )
            st.caption(f"Unavailable nutrition values: {missing}")

        if analysis.get("invalid_fields"):
            invalid = ", ".join(
                field.replace("_", " ").title()
                for field in analysis["invalid_fields"]
            )
            st.caption(f"Invalid nutrition values: {invalid}")

        st.caption(
            "Preliminary project screening, not medical advice."
        )
        # ALLERGENS
        st.markdown("---")
        st.header("Allergen information")

        if product.get("allergens"):
            st.write(product["allergens"])
        else:
            st.warning(
                "Allergen information unavailable. Check the product packaging."
            )

        if st.button("Clear selected product"):
            st.session_state.selected_product = None
            st.session_state.search_results = []
            st.rerun()

        st.caption(
            "Product data comes from Open Food Facts and may be incomplete."
    )
# --------------------------------------------------
# PRODUCT COMPARISON
# --------------------------------------------------

with tab_compare:

    st.markdown(
        '<div class="section-title">Compare products</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-description">'
        'Search and select two products to compare their ingredients '
        'and nutritional information.'
        '</div>',
        unsafe_allow_html=True
    )

    # PRODUCT SEARCH

    with st.form("comparison_search_form"):

        query = st.text_input(
            "Search products",
            placeholder="Enter product name or barcode"
        )

        search_button = st.form_submit_button("Search Products")

    if search_button:

        query = query.strip()

        if not query:
            st.warning("Enter a product name or barcode.")

        else:

            with st.spinner("Searching products..."):

                if query.isdigit() and len(query) in (8, 12, 13, 14):

                    result = get_product_by_barcode(query)

                    if result.get("success"):
                        st.session_state.compare_search_results = [
                            result["data"]
                        ]
                        st.session_state.compare_search_message = ""

                    else:
                        st.session_state.compare_search_results = []
                        st.session_state.compare_search_message = (
                            result.get("message")
                        )

                else:

                    result = search_products_by_name(query)

                    if result.get("success"):
                        st.session_state.compare_search_results = (
                            result["data"]
                        )
                        st.session_state.compare_search_message = ""

                    else:
                        st.session_state.compare_search_results = []
                        st.session_state.compare_search_message = (
                            result.get("message")
                        )

    if st.session_state.compare_search_message:
        st.warning(st.session_state.compare_search_message)

    # SEARCH RESULTS

    products = st.session_state.compare_search_results

    if products:

        st.markdown("---")
        st.subheader("Search results")

        selected_index = st.selectbox(
            "Choose a product",
            range(len(products)),
            format_func=lambda i: (
                f"{products[i].get('brand') or 'Unknown brand'} - "
                f"{products[i].get('name') or 'Unnamed product'}"
            ),
            key="comparison_product_select"
        )

        selected_product = products[selected_index]

        st.write(
            f"**Brand:** {selected_product.get('brand') or 'Unavailable'}"
        )

        st.write(
            f"**Product:** {selected_product.get('name') or 'Unavailable'}"
        )

        if st.button("Add to Comparison"):

            barcode = selected_product.get("barcode")

            existing_barcodes = [
                product.get("barcode")
                for product in st.session_state.compare_products
            ]

            if barcode in existing_barcodes:
                st.warning("This product is already in your comparison.")

            elif len(st.session_state.compare_products) >= 2:
                st.warning(
                    "You can compare only two products at a time. "
                    "Remove a product first."
                )

            else:
                st.session_state.compare_products.append(selected_product)
                st.success("Product added to comparison.")
                st.rerun()

    # COMPARISON BASKET

    st.markdown("---")
    st.subheader("Your comparison")

    selected_products = st.session_state.compare_products

    st.caption(f"{len(selected_products)}/2 products selected")

    if selected_products:

        for index, product in enumerate(selected_products):

            col1, col2 = st.columns([4, 1])

            with col1:
                st.write(
                    f"**{product.get('brand') or 'Unknown brand'}** — "
                    f"{product.get('name') or 'Unnamed product'}"
                )

            with col2:

                if st.button("Remove", key=f"remove_compare_{index}"):

                    st.session_state.compare_products.pop(index)
                    st.rerun()

    else:
        st.info("No products added yet. Search and add a product above.")

    # COMPARE BUTTON

    if len(selected_products) == 2:

        st.markdown("---")

        if st.button("Compare Products"):

            result = compare_products(selected_products)

            if "error" in result:

                st.error(result["error"])

            else:

                comparison = result["comparison"]

                st.header("Comparison results")

                first, second = st.columns(2)

                for column, product in zip(
                    [first, second], comparison
                ):

                    with column:

                        st.subheader(
                            f"{product['brand']} - {product['name']}"
                        )

                        st.metric(
                            "Total ingredients",
                            product["ingredient_count"]
                        )

                # INGREDIENT COMPARISON

                st.markdown("---")
                st.subheader("Ingredient comparison")

                st.markdown("**Common ingredients**")

                if result["common_ingredients"]:

                    st.write(", ".join(result["common_ingredients"]))

                else:

                    st.write("No common ingredients identified.")

                st.markdown("**Different ingredients**")

                for product_name, ingredients in result[
                    "ingredient_differences"
                ].items():

                    st.markdown(f"**{product_name}**")

                    if ingredients:
                        st.write(", ".join(ingredients))
                    else:
                        st.write("No unique ingredients identified.")

                # NUTRITION COMPARISON

                st.markdown("---")
                st.subheader("Nutritional comparison")

                nutrition_1 = comparison[0]["nutrition"]
                nutrition_2 = comparison[1]["nutrition"]

                nutrient_keys = sorted(
                    {
                        key
                        for nutrition in [nutrition_1, nutrition_2]
                        for key in nutrition
                        if key.endswith("_100g")
                    }
                )

                if nutrient_keys:

                    nutrition_table = []

                    for key in nutrient_keys:

                        nutrition_table.append({

                            "Nutrient": (
                                key.replace("_100g", "")
                                .replace("-", " ")
                                .title()
                                + " (per 100g)"
                            ),

                            comparison[0]["brand"]: (
                                nutrition_1.get(key)
                                if nutrition_1.get(key) is not None
                                else "Unavailable"
                            ),

                            comparison[1]["brand"]: (
                                nutrition_2.get(key)
                                if nutrition_2.get(key) is not None
                                else "Unavailable"
                            )
                        })

                    st.dataframe(
                        nutrition_table,
                        use_container_width=True,
                        hide_index=True
                    )

                else:

                    st.info(
                        "Nutritional information is unavailable."
                    )

    else:

        st.info("Add two products to enable comparison.")
# FOOTER
st.markdown("""
<div class="footer">
    Ingredient transparency · Nutrition insights · Smarter alternatives
    <br><br>
    BuyBetter provides consumer food information, not medical advice.
</div>
""", unsafe_allow_html=True)