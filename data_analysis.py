"""
DecodeLabs Industrial Data Analytics Training Kit
Project 2: Exploratory Data Analysis (EDA) Pipeline
Author: Professional Data Analyst / Software Engineer
"""

import os
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import openpyxl


class IndustrialEDAPipeline:
    def __init__(self, file_path: str):
        """Initializes the EDA Pipeline with the dataset path."""
        self.file_path = file_path
        self.df = None
        
        # Configure plotting styles globally
        sns.set_theme(style="whitegrid")
        plt.rcParams.update({
            'font.size': 11,
            'axes.labelsize': 12,
            'axes.titlesize': 14,
            'xtick.labelsize': 10,
            'ytick.labelsize': 10
        })

    def load_and_sanitize_data(self) -> pd.DataFrame:
        """Loads dataset dynamically based on extension, cleans missing fields, and handles data types."""
        if not os.path.exists(self.file_path):
            raise FileNotFoundError(f"Target file {self.file_path} does not exist.")
            
        print(f"[INFO] Ingesting dataset from path: {self.file_path}")
        
        # Route parsing engine depending on file format extension
        if str(self.file_path).lower().endswith(('.xlsx', '.xls')):
            try:
                self.df = pd.read_excel(self.file_path, engine='openpyxl')
            except ImportError:
                print("[WARNING] 'openpyxl' engine not found. Falling back to default excel parser...")
                self.df = pd.read_excel(self.file_path)
        else:
            self.df = pd.read_csv(self.file_path)
        
        # Chronological normalization
        self.df['Date'] = pd.to_datetime(self.df['Date'])
        
        # Data Forensics: Handle Missing Values
        if 'CouponCode' in self.df.columns:
            self.df['CouponCode'] = self.df['CouponCode'].fillna('NO_COUPON')
        
        print(f"[INFO] Ingestion complete. Matrix dimensions: {self.df.shape}")
        return self.df

    def compute_descriptive_statistics(self):
        """Calculates foundational metrics and checks math equation integrity."""
        print("\n" + "="*50 + "\n[METRICS] CENTRAL TENDENCY & DISPERSION")
        numeric_summary = self.df[['Quantity', 'UnitPrice', 'ItemsInCart', 'TotalPrice']].describe()
        print(numeric_summary)
        
        # Integrity verification checking
        calc_price = self.df['Quantity'] * self.df['UnitPrice']
        max_delta = (self.df['TotalPrice'] - calc_price).abs().max()
        print(f"\n[FORENSICS] Max mathematical variance on pricing formula: {max_delta:.2e}")

    def detect_outliers_iqr(self, column: str = 'TotalPrice') -> pd.DataFrame:
        """Isolates operational anomalies using the Interquartile Range (IQR) technique."""
        q1 = self.df[column].quantile(0.25)
        q3 = self.df[column].quantile(0.75)
        iqr = q3 - q1
        
        lower_bound = q1 - 1.5 * iqr
        upper_bound = q3 + 1.5 * iqr
        
        outliers = self.df[(self.df[column] < lower_bound) | (self.df[column] > upper_bound)]
        
        print("\n" + "="*50 + f"\n[FORENSICS] OUTLIER IDENTIFICATION FOR: {column}")
        print(f"Bounds Formula: [{lower_bound:.2f}, {upper_bound:.2f}]")
        print(f"Identified Outliers Count: {len(outliers)} rows")
        if not outliers.empty:
            print(outliers[['OrderID', 'Product', 'Quantity', 'UnitPrice', 'TotalPrice']].head(5))
        return outliers

    def generate_categorical_summaries(self):
        """Builds aggregated corporate matrices for executive reporting."""
        print("\n" + "="*50 + "\n[STRATEGY] CORE SEGMENTATION ANALYSIS")
        
        # Product Contribution Performance
        prod_perf = self.df.groupby('Product').agg(
            Total_Revenue=('TotalPrice', 'sum'),
            Units_Sold=('Quantity', 'sum'),
            Total_Orders=('OrderID', 'count')
        ).sort_values(by='Total_Revenue', ascending=False)
        print("\nProduct Contribution Matrix:")
        print(prod_perf)
        
        # Fulfillment Performance Distribution
        status_counts = self.df['OrderStatus'].value_counts()
        print("\nOrder Fulfillment Distribution:")
        print(status_counts)
        
        # Output summary log matrix to local directory
        prod_perf.reset_index().to_csv('product_performance_summary.csv', index=False)
        print("\n[SUCCESS] Extracted 'product_performance_summary.csv' summary file successfully.")

    def generate_plots(self):
        """Generates clear, sorted, high-resolution visual plots for presentation."""
        print("\n" + "="*50 + "\n[VISUALS] Plotting figures...")

        # 1. Revenue by Product (Sorted Bar Chart)
        prod_rev = self.df.groupby('Product')['TotalPrice'].sum().reset_index().sort_values(by='TotalPrice', ascending=False)
        fig, ax = plt.subplots(figsize=(10, 5))
        sns.barplot(data=prod_rev, x='TotalPrice', y='Product', ax=ax, palette='Blues_r')
        ax.set_title('Total Revenue Contribution by Product Line (Sorted)')
        ax.set_xlabel('Total Gross Revenue ($)')
        ax.set_ylabel('Product Classification')
        plt.tight_layout()
        plt.savefig('01_revenue_by_product.png', dpi=300)
        plt.close()

        # 2. Revenue by Referral Source (Sorted Bar Chart)
        ref_rev = self.df.groupby('ReferralSource')['TotalPrice'].sum().reset_index().sort_values(by='TotalPrice', ascending=False)
        fig, ax = plt.subplots(figsize=(10, 5))
        sns.barplot(data=ref_rev, x='TotalPrice', y='ReferralSource', ax=ax, palette='Greens_r')
        ax.set_title('Acquisition Channel Performance by Gross Revenue (Sorted)')
        ax.set_xlabel('Total Gross Revenue ($)')
        ax.set_ylabel('Marketing Referral Channel')
        plt.tight_layout()
        plt.savefig('02_revenue_by_referral.png', dpi=300)
        plt.close()

        # 3. Order Status Frequency (Sorted Bar Chart)
        status_counts = self.df['OrderStatus'].value_counts().reset_index()
        status_counts.columns = ['OrderStatus', 'Count']
        fig, ax = plt.subplots(figsize=(10, 5))
        sns.barplot(data=status_counts, x='Count', y='OrderStatus', ax=ax, palette='Oranges_r')
        ax.set_title('Logistics Metrics: Order Status Frequency (Sorted)')
        ax.set_xlabel('Volume of Orders')
        ax.set_ylabel('Fulfillment Status')
        plt.tight_layout()
        plt.savefig('03_order_status_distribution.png', dpi=300)
        plt.close()

        # 4. Temporal Revenue Trends (Line Plot)
        self.df['YearMonthStr'] = self.df['Date'].dt.to_period('M').astype(str)
        monthly_rev = self.df.groupby('YearMonthStr')['TotalPrice'].sum().reset_index()
        fig, ax = plt.subplots(figsize=(12, 5))
        sns.lineplot(data=monthly_rev, x='YearMonthStr', y='TotalPrice', marker='o', color='#6A0DAD', linewidth=2.5, ax=ax)
        ax.set_title('Temporal Corporate Revenue Velocity (Jan 2023 - Jun 2025)')
        ax.set_xlabel('Timeline Horizon (Monthly)')
        ax.set_ylabel('Gross Revenue Stream ($)')
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig('04_monthly_revenue_trend.png', dpi=300)
        plt.close()
        
        print("[SUCCESS] All corporate visual files stored securely to disk.")


if __name__ == "__main__":
    # Absolute path system fallback scanner
    home_dir = Path(os.path.expanduser("~"))
    
    search_paths = [
        home_dir / "Downloads" / "Dataset for Data Analytics.xlsx",
        home_dir / "Downloads" / "Dataset for Data Analytics.xlsx - Sheet1.csv",
        home_dir / "Downloads" / "Dataset for Data Analytics.csv",
        Path("Dataset for Data Analytics.xlsx - Sheet1.csv"),
        Path("Dataset for Data Analytics.xlsx")
    ]
    
    TARGET_DATASET = None
    for path in search_paths:
        if path.exists():
            TARGET_DATASET = str(path)
            print(f"[SUCCESS] Dataset mapped absolutely at: '{TARGET_DATASET}'")
            break
            
    if TARGET_DATASET is None:
        print("[CRITICAL] File search exhaustively failed.")
        TARGET_DATASET = "Dataset for Data Analytics.xlsx"

    # Run complete pipeline execution
    try:
        pipeline = IndustrialEDAPipeline(TARGET_DATASET)
        pipeline.load_and_sanitize_data()
        pipeline.compute_descriptive_statistics()
        pipeline.detect_outliers_iqr(column='TotalPrice')
        pipeline.generate_categorical_summaries()
        pipeline.generate_plots()
        
        print("\n" + "="*50)
        print("[FINISHED] Analytical suite complete. Check workspace for clean output report tables and charts.")
        
    except Exception as e:
        print(f"\n[EXECUTION CRITICAL FAILURE] Pipeline execution aborted: {str(e)}")