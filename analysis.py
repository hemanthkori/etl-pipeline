import pandas as pd
import matplotlib.pyplot as plt
import os

def load_data(customers_path, orders_path):
    customers = pd.read_csv(customers_path)
    orders = pd.read_csv(orders_path)
    return customers, orders

def transform_data(customers, orders):
    # Merge customers and orders
    merged = pd.merge(orders, customers, on='customer_id', how='left')
    # Drop records with missing region
    merged = merged.dropna(subset=['region'])
    return merged

def aggregate_data(merged):
    # Calculate total sales by region
    agg = merged.groupby('region')['order_amount'].sum().reset_index(name='total_sales')
    return agg

def visualize_sales(agg):
    if not os.path.exists('images'):
        os.makedirs('images')
    plt.figure()
    plt.bar(agg['region'], agg['total_sales'])
    plt.title('Total Sales by Region')
    plt.xlabel('Region')
    plt.ylabel('Total Sales')
    plt.tight_layout()
    plt.savefig('images/sales_by_region.png')
    plt.close()

def main():
    customers, orders = load_data('customers.csv', 'orders.csv')
    merged = transform_data(customers, orders)
    agg = aggregate_data(merged)
    agg.to_csv('sales_by_region.csv', index=False)
    visualize_sales(agg)

if __name__ == '__main__':
    main()
