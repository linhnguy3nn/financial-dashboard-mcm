## 16-08-2026

> Phát hành phiên bản v3.2.8 mang đến nâng cấp toàn diện cho hệ thống dữ liệu Báo cáo tài chính, chuẩn hoá hoàn toàn theo chuẩn mực kế toán VAS.

- **Đồng nhất API Báo cáo tài chính (Finance):** Tất cả các nguồn cấp dữ liệu (VCI, MAS, KBS) giờ đây đã được đồng nhất về cùng một định dạng chuẩn **Tidy Data (Long-form)**, giúp loại bỏ hoàn toàn sự thiếu nhất quán giữa các nguồn.
- **Chuẩn hoá mã định danh (Semantic ID):** Áp dụng bộ Taxonomy ID chuẩn mực (ví dụ: `BS_CASH_AND_PRECIOUS_METALS`) làm khoá chính, giúp mã nguồn phân tích định lượng không bị gãy sụp đổ khi tên hiển thị của chỉ tiêu thay đổi.
- **Hệ thống tham số mới mạnh mẽ:** 
  - Thay thế tham số `dropna` bằng `drop_empty`.
  - Hỗ trợ tuỳ chỉnh linh hoạt cấu trúc dữ liệu trả về thông qua tham số `format` (`'long'`, `'wide'`, `'time_series'`).
  - Thêm tham số `com_type` giúp hệ thống bóc tách chính xác báo cáo dựa trên loại hình công ty (`Regular`, `Bank`, `Securities`, `Insurance`) khi cơ chế nhận diện tự động không thành công.
- **Nâng cấp tài liệu & Hướng dẫn (Migration):** Cung cấp bảng tham chiếu chi tiết và [tài liệu hướng dẫn nâng cấp](/docs/vnstock-data/nang-cap-phien-ban/v3.2.8) mã nguồn dành riêng cho các thay đổi của phiên bản cập nhật này.

## 03-08-2026

> Phát hành phiên bản v3.2.7 tập trung vào nâng cấp trải nghiệm truy xuất dữ liệu & vá lỗi

- **Khắc phục lỗi tham số kỳ báo cáo cho Finance module - nguồn VCI**: Xử lý triệt để tình trạng dữ liệu báo cáo tài chính bị trộn lẫn. Hiện tại, khi gọi `Finance(..., period='year').balance_sheet()`, kết quả trả về sẽ hoàn toàn chuẩn xác theo cột năm (tránh lẫn với dữ liệu quý), giúp việc phân tích chuỗi thời gian liền mạch.
- **Tự động lấy đủ dữ liệu giao dịch từ Trading module - nguồn CafeF**: Xóa bỏ giới hạn cứng 20 bản ghi mỗi trang của nguồn CafeF. Các hàm dữ liệu (lịch sử giá, giao dịch khối ngoại, tự doanh, thống kê đặt lệnh...) nay tự động lật trang ngầm để trả về đủ giới hạn `limit` bạn yêu cầu.
- **Khắc phục lỗi cắt xén dữ liệu từ Trading module - nguồn VCI**: Xử lý tình trạng dữ liệu bị cắt cụt âm thầm (chỉ trả về ~100 dòng) khi gọi chuỗi thời gian dài. Giờ đây, chỉ cần truyền khoảng ngày `start` và `end`, thư viện sẽ tự động tính toán và phân trang ngầm để lấy trọn vẹn toàn bộ lịch sử giao dịch.

## 03-08-2026

> Phát hành phiên bản v3.2.7 tập trung vào nâng cấp trải nghiệm truy xuất dữ liệu & vá lỗi

- **Khắc phục lỗi tham số kỳ báo cáo cho Finance module - nguồn VCI**: Xử lý triệt để tình trạng dữ liệu báo cáo tài chính bị trộn lẫn. Hiện tại, khi gọi `Finance(..., period='year').balance_sheet()`, kết quả trả về sẽ hoàn toàn chuẩn xác theo cột năm (tránh lẫn với dữ liệu quý), giúp việc phân tích chuỗi thời gian liền mạch.
- **Tự động lấy đủ dữ liệu giao dịch từ Trading module - nguồn CafeF**: Xóa bỏ giới hạn cứng 20 bản ghi mỗi trang của nguồn CafeF. Các hàm dữ liệu (lịch sử giá, giao dịch khối ngoại, tự doanh, thống kê đặt lệnh...) nay tự động lật trang ngầm để trả về đủ giới hạn `limit` bạn yêu cầu.
- **Khắc phục lỗi cắt xén dữ liệu từ Trading module - nguồn VCI**: Xử lý tình trạng dữ liệu bị cắt cụt âm thầm (chỉ trả về ~100 dòng) khi gọi chuỗi thời gian dài. Giờ đây, chỉ cần truyền khoảng ngày `start` và `end`, thư viện sẽ tự động tính toán và phân trang ngầm để lấy trọn vẹn toàn bộ lịch sử giao dịch.

## 22-07-2026

> Phát hành `vnstock_data` phiên bản 3.2.6 giúp sửa lỗi và tối ưu hoá mã nguồn.

- **Sửa lỗi trích xuất thuyết minh báo cáo tài chính (Nguồn VCI):** Cập nhật lại cấu trúc hàm trích xuất thuyết minh báo cáo tài chính để hàm hoạt động ổn định và trả về dữ liệu đầy đủ thay vì kết quả rỗng.

## 18-07-2026

> Phát hành `vnstock_data` phiên bản 3.2.5 mang đến cho bạn nhiều lựa chọn dữ liệu hơn và nâng cao độ ổn định của hệ thống.

- **Thêm nguồn dữ liệu giao dịch mới:** Tích hợp thêm nguồn `asean` và `mbk` giúp bạn có thêm các lựa chọn đáng tin cậy khi phân tích dữ liệu lịch sử giao dịch.
- **Mở rộng tra cứu thông tin doanh nghiệp:** Bổ sung tính năng lấy dữ liệu thông tin niêm yết từ nguồn CafeF giúp bạn dễ dàng theo dõi các thông tin quan trọng của doanh nghiệp.
- **Trải nghiệm mượt mà hơn với nguồn ASEAN:** Khắc phục hoàn toàn tình trạng lỗi kết nối khi lấy dữ liệu các nhóm hàm Insight, Sector và Trading từ nguồn ASEAN.

## 16-07-2026

> Phát hành `vnstock_data` phiên bản 3.2.4 giúp quá trình truy xuất dữ liệu báo cáo tài chính từ nguồn KBS ổn định.

- **Dữ liệu tài chính ổn định hơn:** Hệ thống giờ đây có khả năng tự động xử lý và phục hồi (fallback) khi nhà cung cấp dữ liệu KBS thay đổi định dạng, giúp bạn luôn lấy được đầy đủ báo cáo tài chính mà không lo bị ngắt quãng.

## 24-05-2026

> Phát hành vnstock_data phiên bản 3.2.0 và cập nhật đồng loạt các thư viện trong gói sponsor với những tinh chỉnh nhỏ giúp tăng tính ổn định của hệ thống.

- **Tích hợp Toàn diện Dữ liệu ASEAN (Unified UI)**:
    - Tích hợp luồng dữ liệu từ trung tâm phân tích của Asean Securities, mở rộng mạnh mẽ năng lực phân tích và giúp người dùng tiếp cận dữ liệu với góc nhìn đa chiều:
        - **Insights**: Cung cấp bộ công cụ chuyên sâu đo lường tâm lý thị trường (`sentiment`: breadth, heatmap, contribution), theo vết dòng tiền (`flow`: foreign, proprietary, active). Đào sâu phân tích cấp độ Ngành (`sector`) và Cổ phiếu (`equity`) thông qua biểu đồ Relative Rotation Graph (`rrg`), định giá (`valuation`), so sánh ngang hàng (`peer_compare`), và phân tích dòng lệnh (`order_flow`).
        - **Vĩ mô & Hàng hoá (Macro)**: Thay thế lõi truy xuất dữ liệu Vĩ mô (Kinh tế, Tiền tệ) sang nguồn ASEAN với độ trễ thấp hơn. Tăng cường khả năng tiếp cận tức thời các chỉ số toàn cầu như Lợi suất trái phiếu (`bond_yield`), Lãi suất Fed (`fed_rate`), và các rổ hàng hoá phái sinh chuẩn quốc tế trực tiếp qua `Macro().global` và `Macro().commodity()`.
    - **Tương thích & Ổn định**:
        - Khi người dùng truy xuất các hàng hoá đặc thù của Việt Nam (VD: Vàng SJC, Thép D10, Lợn Hơi) qua tham số `market="VN"`, hệ thống tự động fallback mượt mà về nguồn SPL cũ, đảm bảo không bị gián đoạn trải nghiệm phân tích số liệu cục bộ.
    - **Trải nghiệm Phát triển**: Toàn bộ các endpoints mới được dán nhãn `[Experimental]` khi gọi lệnh `show_api()`, giúp các nhà phân tích phân biệt và nắm bắt nhanh chóng kho công cụ mới này.

  **Chi tiết cấu trúc API Tree (Các hàm mới & nâng cấp):**

```bash
├── Insights
│   ├── equity()
│   │   ├── order_flow() -> DataFrame # Phân bổ dòng tiền chủ động
│   │   ├── order_flow_history() -> DataFrame # Lịch sử giao dịch & dòng lệnh
│   │   ├── peer_compare() -> DataFrame # So sánh với các mã cùng ngành
│   │   └── rrg() -> DataFrame # Sức mạnh tương đối (RRG)
│   ├── flow
│   │   ├── active() -> DataFrame # Dòng tiền chủ động mua/bán
│   │   ├── foreign() -> DataFrame # Giao dịch khối ngoại (FII)
│   │   └── proprietary() -> DataFrame # Giao dịch tự doanh
│   ├── sector()
│   │   ├── flow() -> DataFrame # Dòng tiền tổng hợp toàn ngành
│   │   ├── flow_intraday() -> DataFrame # Dòng tiền ngành trong ngày
│   │   ├── index_intraday() -> DataFrame # Chỉ số ngành trong ngày
│   │   ├── members() -> DataFrame # Chỉ số tài chính của các mã trong ngành
│   │   ├── rrg() -> DataFrame # Sức mạnh tương đối ngành (RRG)
│   │   └── valuation() -> DataFrame # Tỷ số định giá ngành
│   └── sentiment
│       ├── breadth() -> DataFrame # Độ rộng thị trường
│       ├── contribution() -> DataFrame # Top đóng góp điểm số
│       └── heatmap() -> DataFrame # Bản đồ nhiệt toàn thị trường
└── Macro
    ├── commodity()
    │   ├── coke() -> DataFrame # Giá Hợp đồng tương lai Than Cốc
    │   ├── corn() -> DataFrame # Giá Ngô Mỹ
    │   ├── gas() -> DataFrame # Khí tự nhiên / Xăng dầu VN
    │   ├── gold() -> DataFrame # Vàng thế giới / Vàng SJC
    │   ├── iron_ore() -> DataFrame # Quặng sắt Trung Quốc
    │   ├── listing() -> DataFrame # Danh sách hàng hoá hỗ trợ
    │   ├── oil_crude() -> DataFrame # Dầu thô WTI
    │   ├── pork() -> DataFrame # Giá Lợn Hơi VN / TQ
    │   ├── related_industry() -> DataFrame # Nhóm ngành liên quan Hàng hoá
    │   ├── related_stock() -> DataFrame # Nhóm cổ phiếu liên quan Hàng hoá
    │   ├── soybean() -> DataFrame # Giá Đậu nành Mỹ
    │   ├── steel() -> DataFrame # Thép HRC thế giới / Thép D10 VN
    │   └── sugar() -> DataFrame # Giá Đường London
    ├── currency()
    │   ├── deposit_rate() -> DataFrame # Lãi suất huy động
    │   ├── exchange_rate() -> DataFrame # Tỷ giá trung tâm
    │   ├── interbank_rate() -> DataFrame # Lãi suất liên ngân hàng
    │   ├── omo() -> DataFrame # Nghiệp vụ thị trường mở (OMO)
    │   └── policy_rate() -> DataFrame # Lãi suất điều hành
    ├── economy()
    │   ├── cpi() -> DataFrame # Chỉ số giá tiêu dùng (CPI)
    │   ├── credit() -> DataFrame # Tăng trưởng tín dụng
    │   ├── fdi() -> DataFrame # Vốn đầu tư trực tiếp nước ngoài
    │   ├── gdp() -> DataFrame # Tổng sản phẩm quốc nội (GDP)
    │   ├── import_export() -> DataFrame # Xuất nhập khẩu
    │   ├── money_supply() -> DataFrame # Cung tiền M2
    │   ├── state_budget() -> DataFrame # Thu ngân sách nhà nước
    │   └── total_investment() -> DataFrame # Tổng vốn đầu tư
    └── global
        ├── bond_yield() -> DataFrame # Lợi suất TPCP (VN / Mỹ)
        ├── fed_rate() -> DataFrame # Lãi suất Fed
        └── index() -> DataFrame # Các chỉ số thế giới (DXY, SPX...)
```

## 12-05-2026

> Cập nhật vnstock installer GUI v3.1.2 & CLI v3.0.2

- **Nhận diện mẫu Venv**: Đồng bộ cơ chế nhận diện các tên thư mục môi trường ảo phổ biến (`venv`, `.venv`, `env`).
- **Cảnh báo tương tác**: Bổ sung hộp thoại xác nhận khi người dùng cung cấp đường dẫn không theo quy chuẩn môi trường ảo.
- **Cơ chế an toàn**: Kiểm tra sự tồn tại của tệp `pyvenv.cfg` và các mẫu định danh venv trước khi thực hiện thao tác sửa đổi thư mục môi trường ảo bị lỗi.
- **Gợi ý đường dẫn thông minh**: Tự động gợi ý thêm hậu tố `.venv` nếu người dùng chọn thư mục dự án làm nơi cài đặt môi trường ảo.

## 05-05-2026 (v3.1.7)

- Bổ sung khả năng truy xuất tài liệu và báo cáo tài chính cho từng mã chứng khoán. Người dùng có thể truy xuất hàng loạt liên kết đến file báo cáo tài chính định dạng PDF thông qua lập trình đơn giản.

```python
from vnstock_data import Fundamental
fun = Fundamental()
fun.equity('FPT').filing(doc_type='annual_report')
```

- Tinh chỉnh chức năng hàm tiện ích `show_api` để hiển thị thông tin cây API trọn vẹn hơn theo từng cấp. 
    - Ví dụ để xem tất cả cấu trúc bên dưới nhóm hàm `Reference` có thể gọi `show_api('Reference')` 
    - Để xem chi tiết sâu hơn 1 cấp nữa, có thể sử dụng cú pháp chaining dạng `show_api('Reference.equity')`

## 02-05-2026 (v3.1.6)

- Sửa lỗi xảy ra với `vnstock_data/explorer/vci/listing.py", line 35, in all_symbols` xung đột thư viện sau khi code bị làm rối.

## 01-05-2026 (v3.1.5)

- Cập nhật khả năng tuỳ chỉnh điều kiện lọc cho hàm lọc dữ liệu cổ phiếu từ VCI trong giao diện hợp nhất tại lớp `Insights`
- Sửa lỗi `ProxyConfig.update_forward_refs()` trong `vnstock_data/core/utils/client.py` khi gọi lệnh mẫu `Company(symbol='VIC', source='KBS').overview()`

## 29-04-2026 (v3.1.4)

- Cập nhật CLI Installer phiên bản 3.1.4
    - Bổ sung danh sách mapping chính xác các chỉ số index từ HNX, UPCOM để truy xuất dữ liệu lịch sử ohlcv từ VCI

## 27-03-2026

- Cập nhật CLI Installer phiên bản 3.0.2
    - Tự động nhận diện API Key đã lưu trong môi trường thay vì yêu cầu người dùng nhập lại.
    - Tinh chỉnh thiết lập để người dùng tiện cài đặt bộ thư viện trên Google Colab, không yêu cầu bắt buộc phải kết nối Google Drive.
    - Nâng cấp cơ chế bỏ qua thông báo chuyển đổi câu lệnh import từ vnstock sang vnstock_data gây phiền phức

## 23-04-2026 (v3.1.3)

- **Chuẩn hoá & Mở rộng Báo cáo Tài chính (Fundamental & Financial Health)**:
    - Mở rộng Schema tài chính với các trường dữ liệu chi tiết từ nguồn MAS.
    - Định chuẩn hóa bộ tiêu chí đánh giá cho 4 nhóm ngành: Ngân hàng, Chứng khoán, Bảo hiểm và Đa ngành theo tiêu chuẩn phân tích chung tương tự giao diện tại TCBS.
- **Hạ tầng & Tối ưu hóa (Infrastructure & Refactoring)**:
    - Nâng cấp các module tiện ích lõi (`client.py`, `user_agent.py`) để cải thiện hiệu năng kết nối và quản lý User-Agent.
- **Sửa lỗi & Ổn định hệ thống (Bug Fixes)**:
    - Khắc phục triệt để lỗi sai tỷ lệ giá (price scaling) cho các tài sản Chỉ số (Index) và Phái sinh (Derivative) tại module `quote` (nguồn KBS).
    - Sửa lỗi truy xuất dữ liệu danh sách niêm yết (listing) và báo giá (quote) cho nguồn Dukascopy.
    - Xử lý các lỗi nhỏ trong UI Registry và logic phân loại ngành giúp hệ thống hoạt động chính xác hơn.
- **Chuyển đổi giao thức dữ liệu VCI (API Migration)**:
    - Chuyển đổi toàn bộ quy trình lấy danh sách (Listing) và mã ngành (ICB) từ nguồn VCI từ GraphQL sang REST API để tăng độ ổn định và tốc độ phản hồi.

## 12-04-2026

> Phần mềm `vnstock_data` cập nhật phiên bản 3.1.0: Hoàn thiện bộ dữ liệu hợp nhất (Unified UI) và bổ sung bổ sung dữ liệu thị trường Quốc tế.

- **Thị trường Quốc tế & Crypto**:
    - Tích hợp dữ liệu tiền mã hoá (Cryptocurrency) thông qua API Binance Spot (hỗ trợ dữ liệu `ohlcv`, `order_book`, `intraday`, `quote`). Khung kiến trúc được trang bị thuật toán chờ và gửi lại để duy trì kết nối khi gặp giới hạn truy vấn API.
    - Xây dựng kiến trúc Explorer cung cấp biểu đồ đa khung thời gian cho Ngoại hối (Forex), Hàng hoá (Commodity) và các chỉ số toàn cầu thông qua Dukascopy và ForexSB. Cung cấp bộ cấu hình Múi giờ gốc sang múi giờ Hệ thống (`Asia/Ho_Chi_Minh`).
- **Thị trường Nội địa (Unified UI)**:
    - Nâng cấp API cho thị trường chỉ số (Index Market): Hệ thống hỗ trợ lấy bộ dữ liệu thống kê giao dịch lịch sử của tất cả các loại chỉ số thông qua phương thức `trade_history()`. Hỗ trợ tên chỉ số quy chuẩn để tra lệnh.
    - Bổ sung hàm tóm tắt bức tranh tài chính tổng hợp `financial_health` (tổ hợp 3 bảng báo cáo tài chính và các chỉ số tài chính). Chuẩn hoá chuyển ngữ thẻ Scorecard chuyên ngành: Ngân hàng, Chứng khoán, Bảo hiểm, hỗ trợ trích lọc linh hoạt. Quy chuẩn này lấy cảm hứng từ cấu trúc báo cáo của nền tảng TCBS, giúp duy trì sự nhất quán trong bộ tiêu chí cố định trong phân tích cơ bản cho doanh nghiệp, tránh phải xử lý bộ tiêu chí không thống nhất trong các báo cáo tài chính vốn có nhiều khác biệt giữa các nguồn khác nhau. Sử dụng bộ tiêu chí này giúp người dùng hạn chế phải thay đổi code khi nguồn dữ liệu gặp sự cố hoặc phiên bản phần mềm thay đổi ảnh hưởng tới bộ tiêu chí này.

  -Nguồn dữ liệu cung cấp dữ liệu tài chính cho các hàm tại Unified UI được chuyển đổi từ KBS sang MAS để tăng số kỳ báo cáo tài chính lên trên 10 năm, thay vì bị giới hạn 4 kỳ mặc định của API từ KBS.

- Tối ưu tra cứu dữ liệu Vĩ mô (Macro) và Hàng hoá: Áp dụng kỹ thuật quét lùi tự động và đắp điền dữ liệu khuyết rỗng (Forward-fill) để xử lý hoàn thiện độ trễ công bố thông tin, giảm thiểu phát sinh lỗi.
- Cải thiện khả năng chuẩn hoá symbol nhập nhập vào hàm của CafeF để nhận diện các chỉ số chính xác VNINDEX/HOSE, HNXINDEX/HNX, UPCOMINDEX/UPCOM và VN30.
- Tái cấu trúc chuẩn thư viện: Áp dụng chuẩn hoá, bổ sung tham số định danh nhà cung cấp `source` theo yêu cầu từ phiên bản.
- **Tài liệu Agent Guide**:
    - Cập nhật mô tả các hàm và nguồn dữ liệu bổ sung
    - Cung cấp schema dữ liệu chuẩn hoá giúp xác định mô hình dữ liệu và xây dựng sản phẩm tin cậy hơn, giảm thiểu việc phải chạy từng đoạn code để kiểm tra cấu trúc dữ liệu.
- **Bổ sung bộ Notebook hoàn chỉnh**:
    - Bổ sung bộ Notebook hoàn chỉnh về các hàm tại Unified UI và theo kiểu gọi Adapter Pattern (thay đổi tham số source kiểu cũ) phản ánh đầy đủ trạng thái mới nhất của thư viện.

## 07-04-2026

> Phát hành `vnstock_data` phiên bản 3.0.1 sửa các lỗi quan trọng và tinh chỉnh trải nghiệm người dùng.

- **Unified UI**: Bổ sung hàm `cash_flow` vào giao diện hợp nhất; cập nhật mô tả cho hàm `trade_history` (thống kê giao dịch, giá chứng khoán trước khi pha loãng).
- **Nguồn KBS**: Sửa lỗi chia điểm index cho 1000 và lỗi 502 Bad Gateway do web phân định lại cấu trúc URL; tinh chỉnh chuẩn hoá tên chỉ tiêu tài chính và thông tin định danh User Agent.
- **Nguồn MBK (Vĩ mô)**: Cải thiện thuật toán truy xuất dữ liệu theo tham số `length` và tự động *forward fill* để khắc phục lỗi trả về dữ liệu rỗng.
- **Nguồn SPL (Hàng hoá)**: Sửa lỗi truy xuất dữ liệu null sinh ra do không khớp cấu hình múi giờ.
- **Nguồn VCI**: Bổ sung cơ chế tương thích pandas cho hàm map và applymap để hoạt động tốt cho tất cả phiên bản từ 2.1.0 và trước đó.

## 11-03-2026

> **Phát hành vnstock_data 3.0.0: Thế hệ mới với Unified UI và Thị trường Quốc tế.**
>
> Phiên bản 3.0.0 không chỉ là một bản cập nhật thông thường, mà là bước chuyển mình quan trọng của hệ sinh thái Vnstock. Chúng tôi mang đến kiến trúc 7 lớp tiêu chuẩn nghiệp vụvà trải nghiệm lập trình (DX) được nâng cấp vượt trội.

- **Kiến trúc 7 Lớp & Unified UI (U2)**:
    - Hoàn thiện mô hình **Unified UI** với 7 phân vùng chức năng rõ rệt: `Reference`, `Market`, `Fundamental`, `Analytics`, `Alternative`, `Macro`, và `Insights`.
    - Cách tiếp cận "Vấn đề là trên hết": Bạn không còn phải lo lắng về việc dữ liệu đến từ đâu, chỉ cần tập trung vào việc bạn muốn làm gì (định giá, xem bảng giá hay tra cứu thông tin cơ bản). Chất lượng và nguồn dữ liệu tốt nhất sẽ được Vnstock khuyến nghị. Bạn có thể cá nhân hoá nguồn dữ liệu như cách lập trình cũ nếu muốn để khai thác các chức năng có sẵn nhưng ẩn sâu trong mã nguồn.
    - Bổ sung thông tin hồ sơ (profile) chi tiết cho **Chứng quyền** và **Hợp đồng tương lai**, giúp bạn nắm bắt đầy đủ thông tin sản phẩm trước khi giao dịch.
    - Tích hợp **Lịch sự kiện thị trường** toàn diện: từ dữ liệu lịch sử (nghỉ lễ, sự cố thị trường... từ năm 2000) đến các sự kiện hiện tại và tương lai giúp bạn bao quát toàn cảnh thị trường một cách chuyên sâu.
- **Trợ lý lập trình thông minh (Next-Gen DX)**:
    - Tái kích hoạt tính năng **Autocomplete** và **Docstring** vượt trội trên các IDE (VSCode, PyCharm), giúp việc viết code nhanh và ít lỗi hơn.
    - Bổ sung bộ công cụ khám phá API: `show_api()` để vẽ sơ đồ thư viện ngay trong terminal và `show_doc()` để đọc nhanh hướng dẫn sử dụng cho từng hàm.
    - Tài liệu (Docstrings) đã được chuyển đổi sang tiếng Anh chuẩn để dễ dàng tiếp cận và phù hợp với tiêu chuẩn lập trình hiện đại và tương tác với AI Agent.
- **Chuẩn hóa & Tối ưu hóa hệ thống**:
    - **Chuẩn hoá dữ liệu bảng giá từ nguồn KBS**: Giải quyết triệt để các vấn đề về hiển thị lô chẵn, lô lẻ; đồng bộ hóa dữ liệu cho đa dạng loại tài sản từ cổ phiếu, phái sinh, chứng quyền đến trái phiếu.
    - Dữ liệu được **tự động chuẩn hóa (Normalization)** từ nhiều nguồn khác nhau về một định dạng duy nhất, giúp việc tính toán và phân tích nhất quán hơn.
    - Cơ chế **Lọc tham số (Kwargs Filtering)**: Giúp giảm thiểu lỗi runtime khi bạn vô tình truyền thừa tham số, tăng tính ổn định cho chương trình.
    - Tối ưu hóa tốc độ tải dữ liệu và cấu trúc nội bộ để sẵn sàng cho các bài toán phân tích dữ liệu lớn.
- **Cập nhật Vnstock Agent Guide**: Tài liệu hướng dẫn chi tiết và các quy tắc cho AI Agent trong lập trình tự động được cập nhật qua Agent Guide [tại đây](https://github.com/vnstock-hq/vnstock-agent-guide/blob/main/docs/vnstock-data/14-unified-ui.md)

---

## 05-03-2026

- **Cập nhật module Unified UI (U2)**: Cập nhật các lớp UI cung cấp cấu trúc lệnh hợp nhất với phân nhóm chặt chẽ lấy cảm hứng từ chuẩn FIX và Bloomberg Terminal giúp điều hướng dễ dàng theo mặc định do Vnstock thiết kế và người dùng không cần cài đặt nguồn dữ liệu. Tài liệu hướng dẫn chi tiết được cập nhật qua Agent Guide [tại đây](https://github.com/vnstock-hq/vnstock-agent-guide/blob/main/docs/vnstock-data/14-unified-ui.md)
- **Bổ sung hàm lấy thông tin Chứng quyền và hợp đồng tương lai**:
    - Cung cấp hàm trong giao diện U2 để lấy thông tin chứng quyền và hợp đồng tương lai thông qua Reference().derivatives().warrant() và Reference().derivatives().futures()
- **Bổ sung hàm lấy thông tin bộ lọc cổ phiếu từ VCI** thông qua U2 tại `Insights().screener()`
- **Cải thiện & bổ sung API nguồn Vĩ mô**:
    - Bổ sung method `interest_rate` để lấy dữ liệu Lãi suất bình quân & Doanh số trên thị trường liên ngân hàng. Hỗ trợ tham số `format='pivot'` (mặc định) để trả về bảng dạng nhóm cột (MultiIndex giống biểu diễn trên website) hoặc `format='long'` để trả về định dạng phẳng (raw format).
    - Tích hợp thêm tham số khoảng thời gian tương đối `length` (ví dụ: `90`, `1Y`, `30D`, `100b`) tương tự như cách sử dụng trong `quote.history`. Tính năng này áp dụng đồng bộ cho tất cả các hàm vĩ mô (`gdp`, `cpi`, `interest_rate`, `exchange_rate` v.v...) để bỏ qua việc nhập ngày bắt đầu `start` và kết thúc `end`.
    - Thay đổi thời gian lấy dữ liệu mặc định (*khi không cung cấp `start`, `end`, hoặc `length`*) là 1 năm (`1Y`) để trả về thông tin ở khoảng thời gian phù hợp và nhẹ.
    - Tài liệu hướng dẫn chi tiết được cập nhật qua Agent Guide [tại đây](https://github.com/vnstock-hq/vnstock-agent-guide/blob/main/docs/vnstock-data/09-macro.md)
- **Cải thiện trải nghiệm sử dụng module lấy dữ liệu hàng hoá**:
    - Tích hợp khả năng lấy thời gian tương đối thông qua tham số `length` tương tự như module `macro` và `quote.history`.
    - Thay đổi thời gian lấy dữ liệu mặc định (*khi không cung cấp `start`, `end`, hoặc `length`*) về 1 năm (`1Y`) thay vì lấy toàn bộ lịch sử như trước đây.
    - Tài liệu hướng dẫn chi tiết được cập nhật qua Agent Guide [tại đây](https://github.com/vnstock-hq/vnstock-agent-guide/blob/main/docs/vnstock-data/10-commodity.md)

## 31-01-2026

> Phát hành phiên bản 2.3.4, sửa lỗi và cải thiện trải nghiệm người dùng

- Chuẩn hoá định dạng dữ liệu giá thành dạng thập phân xx.xx (ngàn) thay vì xxxx (đồng) cho các hàm `history` và `intraday` trong lớp Quote của nguồn dữ liệu KBS.
- Sửa lỗi không cho phép gọi tham số length trong hàm `history` của lớp Quote của nguồn dữ liệu VCI, VND, MAS khi không truyền tham số `start` và `end`.
- Sửa lỗi không nhận diện nguồn VND cho lớp hàm Market
- Cập nhật chương trình cài đặt vnstock installer chế độ GUI và CLI sử dụng `uv` là công cụ quản lý gói thư viện thay cho `pip`, tăng tốc độ cài đặt và giảm 30% thời gian hoàn thành.

## 28-01-2026

> Phát hành phiên bản 2.3.2, sửa lỗi và cải thiện trải nghiệm người dùng

- Chuẩn hoá tham số `period` để lấy dữ liệu báo cáo tài chính cho các phương thức trong lớp Finance của nguồn dữ liệu KBS - cho phép gọi tham số này khi khởi tạo lớp Finance thay vì gọi ở mỗi phương thức.
- Bổ sung tham số `length` cho phép lấy dữ liệu hàng hoá theo cách tính thời gian tương đối so với hiện tại thay vì bắt buộc nhập ngày bắt đầu và kết thúc.
- Tinh chỉnh nhỏ cho lớp Commodity giúp nạp thư viện chính xác, loại bỏ lỗi liên quan nested f-string sinh ra trong quá trình bảo mật mã nguồn.

## 27-01-2026

> Phát hành phiên bản 2.3.1, bổ sung tài liệu hướng dẫn chi tiết Vnstock Agent Guide.

- Bổ sung hàm tiện ích `convert_derivative_symbol` giúp chuyển đổi mã hợp đồng tương lai kiểu cũ (VN30F1M) sang kiểu mới sau áp dụng KRX (tương đương 41I1G2000 tại thời điểm tháng 1/2026)
- Cải thiện nguồn KBS
    - Sửa lỗi không nhận diện nguồn dữ liệu KBS từ Finance wrapper
    - Bổ sung khả năng lấy dữ liệu báo cáo tài chính nhiều năm thay vì cố định 4 năm như phiên bản trước
    - Tự động nhận diện và chuyển đổi mã hợp đồng tương lai sang kiểu mới để gọi các hàm `history` và `intraday` trong lớp hàm Quote.
    - Bổ sung khả năng lấy dữ liệu các mã index phổ biến HNXINDEX, HNXINDEX, UPCOMINDEX, VN30, VN100, HNX30 trong hàm `history` của lớp Quote.
- Cải thiện chung
    - Hiện cảnh báo mã index không có dữ liệu `intraday`.

## 23-01-2026

- Phát hành phiên bản 2.2.0, bổ sung nguồn dữ liệu KBS cho phép truy cập từ các dịch vụ cloud của Google như Google Colab, Kaggle thay vì nguồn VCI bị chặn IP.
- Bổ sung khả năng truy xuất thông tin các bộ chỉ số đầu tư và chỉ số ngành từ HOSE vào Listing class, truy cập được từ mọi giá trị source.
- Cập nhật yêu cầu phiên bản gói phụ thuộc tương thích.

## 21-07-2025

> Phát hành phiên bản Vnstock Data 2.1.3 và nâng cấp cơ chế quản lý license chính xác hơn.

Để thực hiện nâng cấp phiên bản, các bạn vui lòng chạy lại chương trình cài đặt, lưu ý nên chạy thử và trải nghiệm qua môi trường như Github Codespace để hình dung các thay đổi để không làm ảnh hưởng đến chương trình hiện có. Hệ thống **không thể quay lại phiên bản cú sau nâng cấp**.

<div class="flex justify-center">
  <a href="/onboard-member/cai-dat-go-loi/cai-dat-phan-mem" class="cta-primary">Nâng cấp</a>
</div>
<br></br>

### Ads Free

Ẩn banner quảng cáo đối với người dùng đang duy trì gói sponsor trừ những thông báo đặc biệt liên quan đến trải nghiệm người dùng hoặc yêu cầu nâng cấp bắt buộc.

### Vnstock Data Explorer

- Bổ sung nguồn Fmarket vào mã nguồn
- Bổ sung và nâng cấp các API của nguồn VCI
    - Thay thế API các nhóm hàm Quote, Listing class gặp lỗi từ chối truy cập và đổi url
    - Bổ sung bộ API mới cho nhóm hàm thuộc Financial class
        - Cập nhật API mới
        - Cho phép sử dụng tiếp API cũ từ máy tính local nếu muốn.
    - Sửa đổi nhóm hàm Trading cho phép lấy dữ liệu phân tích lịch sử giao dịch & bảng giá
        - Thêm các hàm `foreign_trade` để lấy riêng thông tin giao dịch nước ngoài
        - Loại bỏ các hàm `trading_stats` và `side_stats` trong nhóm hàm thuộc Trading class để không trùng thông tin với hàm `price_board`

## 02-06-2025

### Vnstock Data Explorer

> [!NOTE] Cập nhật phiên bản 2.1.2
> Bổ sung hàm truy xuất dữ liệu lịch sử giao dịch từ VCI với Trading class thay thế dữ liệu từ CafeF gặp lỗi.

Chi tiết hàm bổ sung tại [Nguồn VCI - Thống kê giao dịch](/vnstock-insider-api/vnstock-data/du-lieu-giao-dich#nguồn-vci)

## 06-05-2024

### Vnstock Data Explorer

> [!NOTE] Cập nhật phiên bản 2.1.1
> Cập nhật phiên bản Vnstock Data 2.1.1 sửa lỗi hàm Intraday sau khi triển khai hệ thống KRX từ 5/5/2025 và cải thiện trải nghiệm người dùng.

- [Issue 164](https://github.com/thinh-vu/vnstock/issues/164): Cập nhật tính năng thay đổi user_agent ngẫu nhiên không sử dụng gói fake_user_agent
- [Issue 172](https://github.com/thinh-vu/vnstock/issues/172): Bổ sung hàm `price_board` cho Trading class thuộc nguồn dữ liệu VCI
- [Issue 178](https://github.com/thinh-vu/vnstock/issues/178) và sửa lỗi dữ liệu Intraday sau cập nhật hệ thống KRX cho nguồn VCI và MAS.
- Đóng [Issue 169](https://github.com/thinh-vu/vnstock/issues/169) vì dữ liệu khung thời gian `1W` đã được hỗ trợ sẵn trong thư viện.
- [Issue 166](https://github.com/thinh-vu/vnstock/issues/166) Cập nhật thiết lập rate limit cho các nguồn dữ liệu trong gói tài trợ, tránh hiển thị nhầm thông báo nâng cấp.

## 22-04-2025

### Vnstock Data Explorer

> Phiên bản `vnstock_data` **2.1.0** đánh dấu bước tiến lớn trong khả năng quản lý và mở rộng dữ liệu, với việc áp dụng **cấu trúc Adapter** chuẩn hóa toàn bộ giao tiếp với nguồn cấp dữ liệu.

#### ✨ Những Thay Đổi Quan Trọng

| Hạng mục                   | Thay đổi                                                                                                                                             |
| -------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Cấu trúc thư viện**      | Triển khai mô hình **Adapter Pattern** cho tất cả các lớp dữ liệu (Quote, Trading, Finance, Listing, Company, Macro, Commodity, v.v.).               |
| **Cách gọi hàm**           | Các hàm khi sử dụng Adapter cần truyền **tham số `source`** để xác định rõ nhà cung cấp dữ liệu mong muốn.                                           |
| **Mặc định `source`**      | Tham số `source` **không còn mặc định ngầm định** như phiên bản trước. Nếu không truyền `source` đúng, hàm có thể gây lỗi `NotSupportedError`.       |
| **Hướng dẫn chi tiết hơn** | Bổ sung [bảng tra cứu](/vnstock-insider-api/vnstock-data/kien-truc-thu-vien) phương thức hỗ trợ theo nguồn cấp dữ liệu, và sơ đồ hệ thống trực quan. |

#### 🚨 Lưu Ý Ảnh Hưởng Đến Đoạn Mã Cũ

Nếu bạn đang sử dụng `vnstock_data` theo cách cũ

```python
from vnstock_data import Trading
trading = Trading(symbol='MSN')
quote.history(start="2024-01-01", end="2024-04-01")
```

➡️ Từ phiên bản 2.1.0, đoạn code trên **sẽ lỗi** nếu thông tin `source` không trùng khớp với nguồn cấp dữ liệu hỗ trợ. Cụ thể, bạn cần sửa lại thành:

```python
from vnstock_data import Trading
quote = Quote(source="cafef", symbol="VCI")
quote.history(start="2024-01-01", end="2025-04-18", interval="1D")
```
