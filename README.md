# decodelabs_intership_Task_no_2
1. Programming Language & Core Libraries
Python: The core language powering the entire data pipeline (data_analysis.py).
Pandas: Used for data ingestion (loading the dataset), sanitization (handling missing fields/data types), and calculating categorical summaries (grouping data to find totals).
NumPy: Used underneath Pandas for mathematical calculations, array handling, and managing data distributions.
OpenPyXL: A specialized backend engine integrated into the script to allow Python to read and parse Excel files (.xlsx, .xls) natively.
2. Data Visualization Stack
The script uses a professional combination of Python plotting libraries to render the visual reports:
Matplotlib: Handles the structural layout of the charts, sets custom dimensions, manages text elements (labels, titles), and saves high-resolution images (.png and .jpg) securely to disk.
Seaborn: Used on top of Matplotlib to apply an elegant, high-fidelity presentation theme (sns.set_theme(style="whitegrid")) and auto-generate clean color palettes for complex analytical distributions.
3. Key Data Engineering & Statistical Methods Used
Dynamic File Mapping & Extensions Routing: The code implements fallback paths (checking Downloads and local directories) and checks filename endings to automatically adapt its parsing approach depending on whether the input data is a CSV or an Excel spreadsheet.
Descriptive Statistics: Automatically computes core aggregates of numeric columns (mean, median, standard deviations, distribution spreads).
Outlier Detection via IQR (Interquartile Range): An advanced statistical filter that calculates the 25th percentile (Q1) and 75th percentile (Q3) of columns like TotalPrice, determines an acceptable data boundary, and flags transactional anomalies or extreme values.
Categorical Aggregation: Groups raw data records by categorical keys (like Product or Referral Channels) to evaluate multi-tiered operational metrics like Total_Revenue, Units_Sold, and Total_Orders.
4. Generated Project Outputs
When run, the engine outputs specific assets that track the business's operational health:
product_performance_summary.csv: A clean data summary ranking product performance (e.g., highlighting that Chairs and Printers generated the highest overall revenues while items like Phones generated the least).
01_revenue_by_product.png: A bar or trend chart plotting individual revenue yields per item category.
02_revenue_by_referral.png: A conversion tracker detailing which channels or user recommendations drove the highest financial returns.
03_order_status_distribution.png: A quality-control visualization showing the balance of processing statuses (e.g., Completed, Cancelled, Shipped).
04_monthly_revenue_trend.jpg: A macro-level timeline chart displaying periodic growth trajectories and financial performance over time.
