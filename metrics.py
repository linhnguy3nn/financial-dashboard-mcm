# Capital structure: Long-term debt / Total liabilities, Short-term debt / Total liabilities, 
# Total debt / Equity, Debt / Assets, Debt / Capital  
# Asset structure: Current assets / Total assets, Non-current assets / Total assets, Fixed assets / Total assets  
# Interest / debt burden: Interest expense / Operating expenses, Interest coverage  
# Leverage: Debt / Assets, Debt / Equity, Liabilities / Equity  

import pandas as pd
import numpy as np


ticker = "MCM"

df_bs = pd.read_csv(f"balance_sheet_{ticker}_melted.csv")
df_is = pd.read_csv(f"income_statement_{ticker}_melted.csv")
df_cf = pd.read_csv(f"cash_flow_{ticker}_melted.csv")

def create_pivot_table(df):
    pivot_table = df.pivot_table(index='quarter', 
                                 columns='item', # items chuyển từ dọc thành ngang
                                 values='value', # lấy data từ cột value để điền vào các ô trong pivot table
                                 aggfunc='first') # nếu có 2 giá trị trùng nhau, lấy giá trị đầu tiên
    return pivot_table

df_bs_pivot = create_pivot_table(df_bs)
df_is_pivot = create_pivot_table(df_is)
df_cf_pivot = create_pivot_table(df_cf)

long_term_debt = df_bs_pivot['Nợ dài hạn'] 
short_term_debt = df_bs_pivot['Nợ ngắn hạn']
total_debt = long_term_debt + short_term_debt
total_liab = df_bs_pivot['NỢ PHẢI TRẢ']
equity = df_bs_pivot['Vốn chủ sở hữu']
interest_expense = df_is_pivot['Chi phí lãi vay']
net_revenue = df_is_pivot['Doanh thu thuần']
net_income = df_is_pivot['Lãi/(lỗ) thuần sau thuế']
total_assets = df_bs_pivot['TỔNG CỘNG TÀI SẢN']
operating_profit = df_is_pivot['Lãi/(lỗ) từ hoạt động kinh doanh']
EBIT = operating_profit + np.abs(interest_expense) # EBIT = Lợi nhuận từ hoạt động kinh doanh + Chi phí lãi vay 
net_income = df_is_pivot['Lãi/(lỗ) thuần sau thuế']
net_revenue = df_is_pivot['Doanh thu thuần']

# Capital structure:
long_term_debt_to_total_liab = long_term_debt / total_liab
short_term_debt_to_total_liab = short_term_debt / total_liab
total_debt_to_equity = total_debt / equity
debt_to_capital = total_debt / (total_debt + equity)


# Asset structure:
current_assets_to_total_assets = df_bs_pivot['TÀI SẢN NGẮN HẠN'] / total_assets
non_current_assets_to_total_assets = df_bs_pivot['TÀI SẢN DÀI HẠN'] / total_assets
fixed_assets_to_total_assets = df_bs_pivot['Tài sản cố định'] / total_assets


# Interest / debt burden:
interest_expense_to_total_expenses = np.abs(interest_expense) / (net_revenue - net_income) #Tổng chi phí = net revenue - net income
interest_coverage = EBIT / np.abs(interest_expense)


# Leverage:
debt_to_assets = total_debt / total_assets
debt_to_equity = total_debt / equity
liabilities_to_equity = total_liab / equity
long_term_debt_to_equity = long_term_debt / equity
short_term_debt_to_equity = short_term_debt / equity
interest_expense_to_total_expenses = np.abs(interest_expense) / (net_revenue - net_income) #Tổng chi phí = net revenue - net income

# bổ sung:
roa = net_income / total_assets
roe = net_income / equity
ebit_margin = EBIT / net_revenue
asset_turnover = net_revenue / total_assets

df_ratios = pd.DataFrame({
    'long_term_debt_to_total_liab': long_term_debt_to_total_liab,
    'short_term_debt_to_total_liab': short_term_debt_to_total_liab,
    'long_term_debt_to_equity': long_term_debt_to_equity,
    'short_term_debt_to_equity': short_term_debt_to_equity,
    'total_debt_to_equity': total_debt_to_equity,
    'debt_to_assets': debt_to_assets,
    'debt_to_capital': debt_to_capital,
    'current_assets_to_total_assets': current_assets_to_total_assets,
    'non_current_assets_to_total_assets': non_current_assets_to_total_assets,
    'fixed_assets_to_total_assets': fixed_assets_to_total_assets,
    'interest_expense_to_total_expenses': interest_expense_to_total_expenses,
    'interest_coverage': interest_coverage,
    'interest_expense_to_total_expenses': interest_expense_to_total_expenses,
    'debt_to_equity': debt_to_equity,
    'liabilities_to_equity': liabilities_to_equity,
    'roa': roa,
    'roe': roe,
    'ebit_margin': ebit_margin,
    'asset_turnover': asset_turnover
})

df_ratios = df_ratios.reset_index(names="quarter")
df_ratios["Ticker"] = ticker

df_ratios = df_ratios.replace([np.inf, -np.inf], np.nan)

def validate_metrics(df):
    print("\n========== METRIC VALIDATION ==========")

    numeric_df = df.select_dtypes(include=np.number)

    print(f"NaN values: {numeric_df.isna().sum().sum()}")
    print(f"Inf values: {np.isinf(numeric_df).sum().sum()}")
    print(f"Duplicate rows: {df.duplicated().sum()}")
    print(f"Duplicate quarters: {df['quarter'].duplicated().sum()}")

    print("\nNaN by column:")
    print(numeric_df.isna().sum())

    print("======================================")

validate_metrics(df_ratios)

df_ratios.to_csv(
    f"financial_ratios_{ticker}.csv",
    index=False,
    encoding="utf-8-sig"
)

df_raw_metrics = pd.DataFrame({
    'long_term_debt': long_term_debt,
    'short_term_debt': short_term_debt,
    'total_debt': total_debt,
    'total_liab': total_liab,
    'equity': equity,
    'total_assets': total_assets,
    'net_revenue': net_revenue,
    'net_income': net_income,
    'operating_profit': operating_profit,
    'EBIT': EBIT,
    'interest_expense': interest_expense
})

df_raw_metrics.to_csv(
    f"financial_raw_metrics_{ticker}.csv",
    index=False,
    encoding="utf-8-sig"
)


metric_labels = {
    'long_term_debt_to_total_liab': 'Long-term Debt / Total Liabilities',
    'short_term_debt_to_total_liab': 'Short-term Debt / Total Liabilities',
    'long_term_debt_to_equity': 'Long-term Debt / Equity',
    'short_term_debt_to_equity': 'Short-term Debt / Equity',
    'total_debt_to_equity': 'Total Debt / Equity',
    'debt_to_assets': 'Debt / Assets',
    'debt_to_capital': 'Debt / Capital',
    'current_assets_to_total_assets': 'Current Assets / Total Assets',
    'non_current_assets_to_total_assets': 'Non-current Assets / Total Assets',
    'fixed_assets_to_total_assets': 'Fixed Assets / Total Assets',
    'interest_expense_to_total_expenses': 'Interest Expense / Total Expenses',
    'interest_coverage': 'Interest Coverage',
    'debt_to_equity': 'Debt / Equity',
    'liabilities_to_equity': 'Liabilities / Equity',
    'roa': 'Return on Assets (ROA)',
    'roe': 'Return on Equity (ROE)',
    'ebit_margin': 'EBIT Margin',
    'asset_turnover': 'Asset Turnover'
}

