#!/usr/bin/env python3
"""
UK Property Price Data Transformations
Generates analytical reports from uk_pp_main table
"""

import pandas as pd
from sqlalchemy import create_engine
import sys

def main():
    # Database connection
    conn_string = "postgresql://kestra:k3str4@postgres_kestra:5432/kestraDB"
    engine = create_engine(conn_string)
    
    print("Loading data from PostgreSQL...")
    # Load only necessary columns and limit to recent data if dataset is too large
    query = """
    SELECT transaction_id, price, date_of_transfer, postcode, property_type, 
           district, town_city, county 
    FROM uk_pp_main 
    WHERE date_of_transfer >= '2020-01-01'
    ORDER BY date_of_transfer DESC
    """
    df = pd.read_sql(query, engine)
    print(f"✅ Loaded {len(df):,} records")
    
    # Extract date components
    df['year'] = pd.to_datetime(df['date_of_transfer']).dt.year
    df['month'] = pd.to_datetime(df['date_of_transfer']).dt.month
    df['weekday'] = pd.to_datetime(df['date_of_transfer']).dt.day_name()
    
    # Report 1: District and Town Property Sales
    print("Generating Report 1: District and Town Sales...")
    try:
        report1 = df.groupby(['year', 'month', 'district', 'town_city']).agg(
            total_transactions=('transaction_id', 'count'),
            avg_price=('price', 'mean')
        ).round(2).reset_index()
        report1 = report1.sort_values(['year', 'month', 'district', 'town_city'], 
                                       ascending=[False, True, True, True])
        report1.to_sql('district_town_sales_report', engine, if_exists='replace', index=False)
        print(f"✅ Report 1 completed: {len(report1):,} rows")
    except Exception as e:
        print(f"❌ Report 1 failed: {e}")
        raise
    
    # Report 2: Yearly Transaction Summary
    print("Generating Report 2: Yearly Transaction Summary...")
    report2 = df.groupby('year').agg(
        total_transactions=('transaction_id', 'count'),
        avg_price=('price', 'mean')
    ).round(2).reset_index()
    report2 = report2.sort_values('year', ascending=False)
    report2.to_sql('yearly_transaction_summary', engine, if_exists='replace', index=False)
    print(f"✅ Report 2 completed: {len(report2):,} rows")
    
    # Report 3: Property Type Summary
    print("Generating Report 3: Annual Property Type Summary...")
    report3 = df.groupby(['year', 'property_type']).agg(
        total_transactions=('transaction_id', 'count'),
        avg_price=('price', 'mean'),
        min_price=('price', 'min'),
        max_price=('price', 'max')
    ).round(2).reset_index()
    report3 = report3.sort_values(['year', 'avg_price'], ascending=[True, False])
    report3.to_sql('annual_property_type_summary', engine, if_exists='replace', index=False)
    print(f"✅ Report 3 completed: {len(report3):,} rows")
    
    # Report 4: County Monthly Sales
    print("Generating Report 4: County Monthly Sales...")
    report4 = df.groupby(['county', 'year', 'month']).size().reset_index(name='monthly_sales')
    report4 = report4.sort_values(['county', 'year', 'month'])
    report4.to_sql('cumulative_sales_by_county', engine, if_exists='replace', index=False)
    print(f"✅ Report 4 completed: {len(report4):,} rows")
    
    # Report 5: Sales by Weekday
    print("Generating Report 5: Sales by Weekday...")
    report5 = df.groupby('weekday').agg(
        total_sales=('transaction_id', 'count'),
        avg_price=('price', 'mean')
    ).round(2).reset_index()
    report5 = report5.sort_values('total_sales', ascending=False)
    report5.to_sql('sales_by_weekday', engine, if_exists='replace', index=False)
    print(f"✅ Report 5 completed: {len(report5):,} rows")
    
    print("\n✅ All transformations completed successfully!")
    engine.dispose()
    return 0

if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        sys.exit(1)
