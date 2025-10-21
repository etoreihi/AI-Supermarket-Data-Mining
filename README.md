# Data Mining - Supermarket Simulation

## Overview

This project is a web-based supermarket simulation that allows users to interactively select products and build transactions. After adding at least 5 transactions, the system performs two types of data mining analyses: **K-Means Clustering** and **Association Rule Mining** using the **Apriori algorithm**. The interface is designed to be user-friendly, with features like category tagging and a real-time item search bar.

## Technologies Used

- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Python (Flask)
- **Data Mining:** K-Means Clustering, Apriori Association Rule Mining

## Features

- ✨ Interactive interface with 25 distinct supermarket items
- 🛒 Transaction builder via checkbox interface
- 🔍 Live search bar to filter items by name
- 🎲 Auto-generation of sample transactions for testing
- 📊 K-Means Clustering to group transactions by similarity
- 🔗 Apriori-based association rule mining with support, confidence, and lift
- 🔄 Reset button to clear all transactions

## Algorithms Used

### K-Means Clustering

An unsupervised learning algorithm that partitions the transaction data into K groups (clusters) based on the similarity of items. In this app, it helps visualize how customer transactions group together based on selected products.

### Apriori Algorithm

A classic algorithm used to mine frequent itemsets and generate association rules from transactional data. It helps uncover patterns like "If a user buys Bread and Eggs, they often also buy Milk."

## Key Implementation Highlights

- JavaScript handles item filtering via live search
- Backend supports manual and randomly generated transaction creation
- Flask backend uses `mlxtend` and `scikit-learn` for data mining

## How to Run

1. Make sure Python 3 is installed on your system.

2. Install the required libraries:
```bash
pip install flask scikit-learn mlxtend pandas
```

3. Open a terminal and navigate to the project folder.

4. Run the application using:
```bash
python app.py
```

5. Open your browser and go to:
```
http://127.0.0.1:5000
```
Or the URL provided in the terminal.
