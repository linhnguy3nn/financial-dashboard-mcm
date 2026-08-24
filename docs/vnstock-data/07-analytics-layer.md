
[Agent Guide](https://vnstocks.com/onboard/agent-guide?tier=sponsor)
[Notebook minh hoạ](https://colab.research.google.com/github/vnstock-hq/vnstock-agent-guide/blob/main/notebooks/01_unified_ui/04_Analytics.ipynb)




> [!NOTE]
> **Lưu ý Quan Trọng**
> * **Cấu trúc dữ liệu (Schema):** Để xem chính xác tên cột, kiểu dữ liệu (`Dtype`) và ý nghĩa của các bảng dữ liệu trả về, vui lòng tham khảo [chi tiết tại đây](schema/04-analytics.md). KHÔNG nên suy đoán tên cột khi viết mã xử lý.
> * **Cách Sử Dụng Nâng Cao:** Hướng dẫn này tập trung vào kiến trúc Unified UI mặc định. Nếu bạn muốn can thiệp sâu vào nguồn dữ liệu, vui lòng tham khảo [Tính Năng Nâng Cao](/docs/vnstock-data/tinh-nang-nang-cao).


## 📌 Tổng Quan

**Analytics Layer** là một layer chuyên biệt cung cấp góc nhìn **định giá thị trường tổng quan** bao gồm biểu đồ P/E, P/B vĩ mô, và đánh giá sức khoẻ cho các rổ chỉ số chứng khoán. Đây là Layer được tách riêng từ mô đun Insights nhằm phục vụ độc lập cho mục tiêu đánh giá định giá rổ chứng khoán ở mức độ toàn cảnh trước khi nhà đầu tư đi sâu vào việc phân tích các mã lẻ.

### 🏗️ Cấu Trúc Nhóm Lệnh

```python
Analytics()
└── .valuation(index)      # Định giá thị trường
    ├── .pe(duration)      # P/E ratio lịch sử
    ├── .pb(duration)      # P/B ratio lịch sử
    └── .evaluation(duration)  # Đánh giá tổng hợp P/E + P/B
```

## Định giá thị trường & Chỉ số (Valuation)

Cung cấp dữ liệu định giá chuẩn P/E, P/B trong quá khứ được tham chiếu theo các chỉ số thị trường vĩ mô (VNINDEX, HNX, UPCOM, v.v.) để phân tích mức độ đắt rẽ hiện tại so với bối cảnh lịch sử.

**Source:** VND  
**Nhóm lệnh:** `insights.valuation`

**Khởi Tạo**

```python
from vnstock_data import Analytics

ana = Analytics()
val = ana.valuation("VNINDEX")  # Cấu hình index mục tiêu (Mặc định: "VNINDEX")
```

**Phương Thức**

| Method         | Tham Số    | Mô Tả                         | Return    |
| -------------- | ---------- | ----------------------------- | --------- |
| `pe()`         | `duration` | P/E ratio lịch sử             | DataFrame |
| `pb()`         | `duration` | P/B ratio lịch sử             | DataFrame |
| `evaluation()` | `duration` | Đánh giá tổng hợp (P/E + P/B) | DataFrame |

**Parameters:**
- `index` (str) khi khởi tạo: Có thể chọn `"VNINDEX"`, `"HNX"`, `"VN30"`.
- `duration` (str) khi gọi method: Khoảng thời gian lịch sử cần lấy. Mặc định là `"5Y"`. Các giá trị tham chiếu: `"1Y"`, `"2Y"`, `"3Y"`, `"5Y"`.

**Ví Dụ**

```python
from vnstock_data import Analytics
ana = Analytics()

df_pe = ana.valuation("VNINDEX").pe(duration="1Y")
print(df_pe.tail())
df_pe_hnx = ana.valuation("HNX").pe(duration="5Y")

df_pb = ana.valuation("VNINDEX").pb(duration="1Y")

df_eval = ana.valuation("VNINDEX").evaluation(duration="5Y")
print(df_eval.head())
```

---

## ⚠️ Lưu Ý Quan Trọng
1. **Migration từ Market Layer**: Nếu trước đây bạn dùng `Market().pe()` trong phiên bản cũ, thiết kế mới bắt buộc bạn di chuyển sang `Analytics().valuation(index).pe()`. Hàm cũ dù vẫn còn hoạt động có thể sẽ hiển thị cảnh báo deprecation warning.
2. **Default Arguments**: Luôn ưu tiên truyền tham số rõ ràng thay vì ngầm định theo vị trí, ví dụ  `.pe(duration="5Y")`).
