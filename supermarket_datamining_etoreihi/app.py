from flask import Flask, render_template, request
from sklearn.cluster import KMeans
from mlxtend.frequent_patterns import apriori, association_rules
from mlxtend.preprocessing import TransactionEncoder
import pandas as pd
import random

app = Flask(__name__)
transactions = []

# 25 distinct items
items = [
    "Milk", "Bread", "Eggs", "Apples", "Chicken", "Cheese", "Basketball",
    "Toothpaste", "Shampoo", "Chocolate", "Cereal", "Orange Juice", "Yogurt",
    "Bananas", "Soap", "Toilet Paper", "Pasta", "Rice", "Tomatoes", "Lettuce",
    "Ice Cream", "Water Bottle", "Chips", "Detergent", "Coffee"
]

@app.route("/", methods=["GET", "POST"])
def index():
    global transactions

    # Handle form submission
    if request.method == "POST":
        if "reset" in request.form:
            transactions = []
        elif "generate" in request.form:
            for _ in range(5):
                num_items = random.randint(2, 6)
                sample = random.sample(items, num_items)
                transactions.append(set(sample))
        else:
            selected_items = request.form.getlist("item")
            if selected_items:
                transactions.append(set(selected_items))

    clusters = []
    rules = []

    if len(transactions) >= 5:
        # Convert to DataFrame
        te = TransactionEncoder()
        te_ary = te.fit_transform(transactions)
        df = pd.DataFrame(te_ary, columns=te.columns_)

        # KMeans Clustering
        kmeans = KMeans(n_clusters=2, random_state=42, n_init='auto')
        clusters = kmeans.fit_predict(df).tolist()

        # Apriori + Rules
        frequent_itemsets = apriori(df, min_support=0.2, use_colnames=True)
        if not frequent_itemsets.empty:
            rules_df = association_rules(frequent_itemsets, metric="lift", min_threshold=1.0)
            rules = rules_df.to_dict(orient="records")

    return render_template(
        "index.html",
        items=items,
        transactions=transactions,
        clusters=clusters,
        rules=rules
    )

if __name__ == "__main__":
    app.run(debug=True)
