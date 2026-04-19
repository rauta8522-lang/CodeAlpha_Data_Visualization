import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# --- TASK 3: DATA VISUALIZATION ---

def main():
    # 1. Creating a Professional Dataset
    # We are using a Sales context (Month, Revenue, Expenses, Category)
    data = {
        'Month': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
        'Revenue': [12000, 15000, 11000, 18000, 22000, 20000, 25000, 23000, 28000, 32000, 35000, 40000],
        'Expenses': [8000, 9500, 8000, 11000, 13000, 12000, 14000, 13000, 15000, 17000, 19000, 21000],
        'Category': ['Electronics', 'Fashion', 'Home', 'Electronics', 'Fashion', 'Home', 'Electronics', 'Fashion', 'Home', 'Electronics', 'Fashion', 'Home']
    }
    df = pd.DataFrame(data)
    print("✅ Dataset prepared for visualization.")

    # 2. Setting up the visualization style
    sns.set_theme(style="whitegrid")
    plt.figure(figsize=(15, 10))

    # --- GRAPH 1: Revenue Trend (Line Chart) ---
    plt.subplot(2, 2, 1)
    sns.lineplot(data=df, x='Month', y='Revenue', marker='o', color='b', linewidth=2.5)
    plt.title('Monthly Revenue Trend', fontsize=14)
    plt.grid(True, linestyle='--', alpha=0.6)

    # --- GRAPH 2: Revenue vs Expenses (Comparison Bar Chart) ---
    plt.subplot(2, 2, 2)
    # Melting data for side-by-side comparison
    df_melted = df.melt(id_vars='Month', value_vars=['Revenue', 'Expenses'], var_name='Type', value_name='Amount')
    sns.barplot(data=df_melted, x='Month', y='Amount', hue='Type', palette='muted')
    plt.title('Revenue vs Expenses Comparison', fontsize=14)

    # --- GRAPH 3: Revenue Distribution by Category (Pie Chart) ---
    plt.subplot(2, 2, 3)
    category_data = df.groupby('Category')['Revenue'].sum()
    plt.pie(category_data, labels=category_data.index, autopct='%1.1f%%', colors=sns.color_palette('pastel'), startangle=140, explode=[0.05, 0.05, 0.05])
    plt.title('Revenue Distribution by Category', fontsize=14)

    # --- GRAPH 4: Profit Analysis (Derived Column) ---
    plt.subplot(2, 2, 4)
    df['Profit'] = df['Revenue'] - df['Expenses']
    sns.regplot(data=df, x='Revenue', y='Profit', color='g')
    plt.title('Revenue vs Profit Correlation', fontsize=14)

    # Final Layout Adjustment
    plt.tight_layout()
    print("✅ Displaying Task 3 Visualizations...")
    plt.show()

if __name__ == "__main__":
    main()