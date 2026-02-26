import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
import logging

from mlxtend.frequent_patterns import fpgrowth, association_rules

# =========================================================
# PATH SETUP (AUTO-CREATE FOLDERS)
# =========================================================
DATA_PATH = os.path.join("outputs", "data")
MBA_FIG_PATH = os.path.join("outputs", "figures", "mba_fig")

os.makedirs(DATA_PATH, exist_ok=True)
os.makedirs(MBA_FIG_PATH, exist_ok=True)


# =========================================================
# MAIN FUNCTION
# =========================================================
def perform_market_basket_analysis(
        df,
        country=None,
        min_support=0.05,
        min_confidence=0.4,
        min_lift=1.0,
        top_rules=20):

    try:
        print("\nStarting Market Basket Analysis...\n")

        # -------------------------------
        # STEP 1 — CLEAN DATA
        # -------------------------------
        df = df.copy()

        df = df[
            (df['Quantity'] > 0) &
            (df['UnitPrice'] > 0) &
            (df['Description'].notnull())
        ]

        if country:
            df = df[df['Country'] == country]
            print(f"Filtered data for country: {country}")

        # -------------------------------
        # STEP 2 — REDUCE DATA SIZE
        # (IMPORTANT FOR MEMORY)
        # -------------------------------
        top_products = df['Description'].value_counts().head(500).index
        df = df[df['Description'].isin(top_products)]

        # -------------------------------
        # STEP 3 — CREATE BASKET MATRIX
        # -------------------------------
        basket = (
            df.groupby(['InvoiceNo', 'Description'])['Quantity']
            .sum()
            .unstack()
            .fillna(0)
        )

        # Convert to BOOLEAN (Huge memory saving)
        basket_encoded = basket > 0

        print("Basket shape:", basket_encoded.shape)

        # -------------------------------
        # STEP 4 — FP-GROWTH (FASTER)
        # -------------------------------
        frequent_itemsets = fpgrowth(
            basket_encoded,
            min_support=min_support,
            use_colnames=True
        )

        print("Frequent itemsets:", len(frequent_itemsets))

        # -------------------------------
        # STEP 5 — ASSOCIATION RULES
        # -------------------------------
        rules = association_rules(
            frequent_itemsets,
            metric="confidence",
            min_threshold=min_confidence
        )

        rules = rules[rules['lift'] >= min_lift]
        rules = rules.sort_values(by='lift', ascending=False).head(top_rules)

        # Add rule number
        rules.reset_index(drop=True, inplace=True)
        rules['Rule No.'] = rules.index + 1

        # -------------------------------
        # STEP 6 — SAVE CSV OUTPUT
        # -------------------------------
        csv_path = os.path.join(DATA_PATH, "final_association_rules.csv")
        rules.to_csv(csv_path, index=False)
        print(f"Rules saved → {csv_path}")

        # -------------------------------
        # STEP 7 — VISUALIZATION
        # -------------------------------

        # Confidence chart
        plt.figure(figsize=(10, 6))
        plt.barh(rules['Rule No.'].astype(str), rules['confidence'])
        plt.xlabel("Confidence")
        plt.title("Top Association Rules by Confidence")
        plt.tight_layout()

        fig1 = os.path.join(MBA_FIG_PATH, "top_association_rules.png")
        plt.savefig(fig1, dpi=300)
        plt.close()

        # Lift chart
        plt.figure(figsize=(10, 6))
        plt.barh(rules['Rule No.'].astype(str), rules['lift'])
        plt.xlabel("Lift")
        plt.title("Top Association Rules by Lift")
        plt.tight_layout()

        fig2 = os.path.join(MBA_FIG_PATH, "top_rules_by_lift.png")
        plt.savefig(fig2, dpi=300)
        plt.close()

        print("\nMarket Basket Analysis Complete")

        return rules

    except Exception as e:
        logging.error(f"MBA failed: {e}")
        print("Error during MBA:", e)
        raise