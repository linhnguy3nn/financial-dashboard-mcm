import pandas as pd
from vnstock.api.financial import Finance


symbol = "MCM"
fn = Finance(symbol=symbol, source="VCI")

print(f"Loading financial statements for {symbol}...")

reports = {
    "balance_sheet": fn.balance_sheet(period="quarter"),
    "income_statement": fn.income_statement(period="quarter"),
    "cash_flow": fn.cash_flow(period="quarter")
}


if all (df is not None and not df.empty for df in reports.values()):
    print("\n--- BẢNG CÂN ĐỐI KẾ TOÁN (10 DÒNG ĐẦU) ---")
    print(reports["balance_sheet"].head(10))

    print("\n--- BÁO CÁO KẾT QUẢ HOẠT ĐỘNG KINH DOANH (10 DÒNG ĐẦU) ---")
    print(reports["income_statement"].head(10))

    print("\n--- BÁO CÁO LƯU CHUYỂN TIỀN TỆ (10 DÒNG ĐẦU) ---")
    print(reports["cash_flow"].head(10))



    for name, df in reports.items():
        output_file = f"{name}_{symbol}.csv"
        df.to_csv(output_file, index=False, encoding="utf-8-sig")
        print(f"\n Đã lưu dữ liệu vào: {output_file}")

else:
    print("\n[LỖI] Không tìm thấy dữ liệu.")



