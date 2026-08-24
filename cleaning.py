from datetime import datetime
from multiprocessing.reduction import duplicate
import pandas as pd
import numpy as np

df_balance_sheet_MCM = pd.read_csv("balance_sheet_MCM.csv")
df_income_statement_MCM = pd.read_csv("income_statement_MCM.csv")
df_cash_flow_MCM = pd.read_csv("cash_flow_MCM.csv")


reports = {
    "balance_sheet": df_balance_sheet_MCM,
    "income_statement": df_income_statement_MCM,
    "cash_flow": df_cash_flow_MCM
}


for name, df in reports.items():
    print(f"\n--- {name.upper()} ---")

# check duplicate - ko khắc phục
    if df.duplicated().any():
        print(f"Found duplicates in {name}, check the raw data!")
    else:
        print(f'No duplicates found in {name}.')

# check missing values - ko khắc phục
    if df.isnull().any().any():
        print(f"Found null values in {name}, check the raw data!")
    else:
        print(f'No null values found in {name}.')


# phân loại cột để melt
    quarter_columns_balance = [column for column in df_balance_sheet_MCM.columns 
                       if "Q" in column]
    id_columns_balance = [column for column in df_balance_sheet_MCM.columns
                        if column not in quarter_columns_balance]

    quarter_columns_income = [column for column in df_income_statement_MCM.columns
                        if "Q" in column]
    id_columns_income = [column for column in df_income_statement_MCM.columns
                        if column not in quarter_columns_income]

    quarter_columns_cash = [column for column in df_cash_flow_MCM.columns
                        if "Q" in column]
    id_columns_cash = [column for column in df_cash_flow_MCM.columns
                        if column not in quarter_columns_cash]

#transform sang dọc:

    df_balance_sheet_MCM_melted = pd.melt(df_balance_sheet_MCM, 
                                          id_vars=id_columns_balance, 
                                          value_vars=quarter_columns_balance,
                                          var_name='quarter', 
                                          value_name='value')

    df_income_statement_MCM_melted = pd.melt(df_income_statement_MCM,
                                             id_vars=id_columns_income, #các cột phải giữ nguyên, ko đc melt
                                             value_vars=quarter_columns_income, #các cột cần melt
                                             var_name='quarter', #sau khi các cột theo quý bị melt thành dòng, đặt tên cho cột chứa tên quý là gì?
                                             value_name='value' #sau khi các cột theo quý bị melt thành dòng, đặt tên cho cột chứa giá trị là gì?
                                            )

    df_cash_flow_MCM_melted = pd.melt(df_cash_flow_MCM,
                                      id_vars=id_columns_cash,
                                      value_vars=quarter_columns_cash,
                                      var_name='quarter',
                                      value_name='value')

# ép format (value -> float)

    df_balance_sheet_MCM_melted['value'] = pd.to_numeric(df_balance_sheet_MCM_melted['value'], errors='coerce') # nếu ô nào lỗi/không phải số thì thành NaN (không tự điền 0)
    df_income_statement_MCM_melted['value'] = pd.to_numeric(df_income_statement_MCM_melted['value'], errors='coerce')
    df_cash_flow_MCM_melted['value'] = pd.to_numeric(df_cash_flow_MCM_melted['value'], errors='coerce')

# add metadata (tgian crawl + mã cổ phiếu)
    df_balance_sheet_MCM_melted['Ticker'] = "MCM"
    df_income_statement_MCM_melted['Ticker'] = "MCM"
    df_cash_flow_MCM_melted['Ticker'] ='MCM'
    
    df_balance_sheet_MCM_melted['Updated_at'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    df_income_statement_MCM_melted['Updated_at'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    df_cash_flow_MCM_melted['Updated_at'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# save to csv

    df_balance_sheet_MCM_melted.to_csv(f"balance_sheet_MCM_melted.csv", index=False, encoding="utf-8-sig")
    df_income_statement_MCM_melted.to_csv(f"income_statement_MCM_melted.csv", index=False, encoding="utf-8-sig")
    df_cash_flow_MCM_melted.to_csv(f"cash_flow_MCM_melted.csv", index=False, encoding="utf-8-sig")

print("\n--- CLEANING DONE ---")