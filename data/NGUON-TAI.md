# Nguồn gốc các tệp trong data/

Tải ngày 14/11/2026 từ trang chính thức của nơi xuất bản, theo yêu cầu của nhóm (thay cho bước tự đặt tệp vào data/). Đã đối chiếu tác giả, tên bài, tập, số và trang ở trang đầu với trích dẫn trong mục IX của de-cuong.md.

| Tệp | Nguồn tải | Trang đầu ghi | SHA-256 |
| --- | --- | --- | --- |
| vo-cong-nghiep-2011.pdf | https://vjs.ac.vn/index.php/jse/article/download/340/pdf/812 | Tạp chí Các Khoa học về Trái Đất 33(3), 329–336, 9-2011; Võ Công Nghiệp | d32392c08446448f71cd3ca784d95497a0cdd261b5b345c106ff3627fa5df563 |
| tran-anh-vu-2017.pdf | https://vjs.ac.vn/index.php/jse/article/download/10590/pdf/39029 | Vietnam J. Earth Sci. 39(3), 289–302, DOI 10.15625/0866-7187/39/3/10590; Tran Anh Vu, Doan Van Tuyen, Tran Tuan Anh, Dinh Van Toan, Lai Hop Phong | 4871dc9c86c617b915d3c0846ba4789854f206d0f59277bfeb97033fd592a88c |
| powell-cumming-2010-SGP-TR-188-bai.pdf | https://earthsciences.stanford.edu/ERE/pdf/IGAstandard/SGW/2010/powell.pdf | Proceedings 35th Stanford Geothermal Workshop, SGP-TR-188; Tom Powell, William Cumming | 869adc211bf87b77f21497619a7b864812384cbadfcdc74a19cac9ce97c6627c |
| unu-gtp-1996-17.pdf | https://gogn.orkustofnun.is/unu-gtp-report/UNU-GTP-1996-17.pdf (liên kết trên trang ấn phẩm của GRÓ GTP, chuyển hướng từ www.os.is) | UNU Geothermal Training Programme, Reports 1996, Number 17; Tran Trong Thang, "Chemistry of thermal waters in the area from Quangnam-Danang to Baria-Vungtau, Vietnam"; 20 trang | 72041bb2464cc2cdf13063c7d37b31576efa8a82b48eb6cb35b6b821f494a319 |
| doan-2014-SGP-TR-202.pdf | https://pangea.stanford.edu/ERE/pdf/IGAstandard/SGW/2014/Doan.pdf | Proceedings 38th Stanford Geothermal Workshop, SGP-TR-202; Doan Van Tuyen, Tran Anh Vu, Nguyen Thi Kim Thuong, "Geochemical Characteristics of Geothermal Hot Water Sources on the Territory of Vietnam"; 8 trang | 5a3f5e27d720d57b6a9a70387cfe1a1213cb9b4d4a733d266e274d18aaa563a2 |

Tệp powell-cumming-2010-SGP-TR-188-bai.pdf là bài giới thiệu bảng tính, không phải bảng tính. Tệp Liquid_Analysis_v1_Powell-2010-StanfordGW.xls chưa tìm được bản tải chính thức: trang hồ sơ của Stanford (record_detail.php?id=5646) chỉ cho tải bài.

## Còn thiếu

- Bảng tính Liquid_Analysis_v1_Powell-2010-StanfordGW.xls.
- Bách khoa thư địa chất, "Địa nhiệt ứng dụng", tr. 676–679: sách in, không thấy bản trực tuyến.

Ghi chú về unu-gtp-1996-17.pdf: là bản quét, lớp chữ OCR có lỗi (ví dụ "geothennal", "VIE1NAM"). Số liệu phải đọc từ ảnh trang, không chép từ lớp chữ.

Ghi chú về doan-2014-SGP-TR-202.pdf: bài dùng chính bảng tính Liquid_Analysis_v1_Powell-2010-StanfordGW.xls và nêu tên các nhiệt kế đã dùng (Fournier 1977; Arnórsson 1983; Giggenbach 1988; Fournier & Truesdell 1973), nhưng không in phương trình nào.

Đã thử nhưng không lấy được bảng tính `.xls`: (1) pangea/earthsciences.stanford.edu: đường dẫn tệp chuyển hướng tới địa chỉ 404; (2) repository.stategeothermaldata.org: tên miền không còn phân giải; (3) kho GitHub usgin-models/PowellCummingGeothermometry: có tệp .xls nhưng là mô hình nội dung trao đổi dữ liệu của Arizona Geological Survey (trang tính Metadata, FieldList, About, DataRevisions, GasAnalysis, LiquidAnalysis), không có công thức nhiệt kế; (4) Scribd: host bị chặn, và là bản người dùng tải lên, không rõ nguồn gốc.

## Bảng tính Powell & Cumming, bản v3 (KHÔNG CHÍNH THỨC)

- Tệp: `liquid-analysis-v3-powell-cumming-2010-KHONG-CHINH-THUC.xlsx`, SHA-256 `cef456cdcf4781fabeac0e2882cbeebc42c6cebda732399dada7a64a0a000119`.
- Nguồn: do thành viên nhóm tải từ trang Scribd (bản người dùng tải lên, "liquid-analysis-v3-powell-cumming-2010-stanfordgw-xlsx") rồi gửi lên. Không phải bản chính thức của Stanford.
- Thuộc tính tệp: tác giả Thomas S. Powell (tạo 4/9/1999); người lưu lần cuối là một người khác (21/7/2016). Tệp là xlsx thuần, không có macro.
- Trang Info của chính tệp ghi lịch sử phiên bản do Powell viết (v2: sửa hiệu chỉnh Mg; v3: sửa phương trình Na–K–Ca có hiệu chỉnh Mg theo Fournier & Potter 1979, thêm hệ số hơi, thêm nhiệt kế Na/K). Bài Powell & Cumming 2010 mô tả bản v1, nên v3 khác bản mà bài mô tả.
- Chưa đối chiếu được với bản chính thức. Cách giảm rủi ro: so nhiệt độ tính bằng tệp này với Bảng 3 của báo cáo UNU-GTP số 17, một nguồn in độc lập.
- Mọi phương trình lấy từ tệp này phải ghi tên trang tính và ô, và ghi "theo bản v3 không chính thức".

## Nguồn bổ sung cho phép tính thể tích (R5)

Tải ngày 14/11/2026 từ trang chính thức của nơi xuất bản. Đã đối chiếu tác giả, tên bài, tập, trang ở trang đầu.

| Tệp | Nguồn tải | Nội dung | SHA-256 |
| --- | --- | --- | --- |
| usgs-circular-790-1979.pdf | https://pubs.usgs.gov/circ/1979/0790/report.pdf | USGS Circular 790, Assessment of Geothermal Resources of the United States—1978 (Muffler, ed., 1979); 170 trang | fabc71f9986b1689750d935caecbee29213575bde18fb4754f38d5a33687147f |
| doan-2015-bang-telua-VJES-37-1.pdf | https://vjs.ac.vn/index.php/jse/article/download/6553/pdf/24264 | Đoàn Văn Tuyến, Trần Anh Vũ et al., "Kết quả áp dụng phương pháp từ telua nghiên cứu hệ địa nhiệt ở khu vực nguồn nước nóng Bang - Quảng Bình", Tạp chí Các Khoa học về Trái Đất 37(1): 48–56; 9 trang | 5a8d2c4a0f496e1bbc7ceac67b242f61e7e6be4f262add57772189cf6e6e8edb |
| tran-anh-vu-2016-bang-khuc-xa-VJES-38-4.pdf | https://vjs.ac.vn/index.php/jse/article/download/8994/pdf/36571 | Tran Anh Vu et al., "Utilization of seismic refraction data for the study of structure of Bang hot-water source, Le Thuy, Quang Binh", Vietnam J. Earth Sci. 38(4): 393–408, DOI 10.15625/0866-7187/38/4/8994; 16 trang | 4f6f9713f0acf5ef74f75515c09c15530b211c6d03dadd0c99e1e1f7ba3c4912 |
| tran-trong-thang-2021-thong-tin-luan-an.pdf | https://hus.vnu.edu.vn/DATA/IMAGES/2021/08/tt_lats_tran-trong-thang.pdf | Trần Trọng Thắng, Thông tin về luận án tiến sĩ "Tiềm năng năng lượng nguồn tài nguyên địa nhiệt Hưng Hà – Quỳnh Phụ..." (ĐHKHTN, ĐHQGHN); 6 trang; không có diện tích hay chiều dày tầng chứa | 31aeea8531680632bf09032fe0ca28db00e5fbf12c3283b4310a6e1c91efa0b8 |

Ghi chú: bản dự thảo tóm tắt luận án (hus.edu.vn) không tải được (máy chủ không phản hồi; đường dẫn tương ứng trên hus.vnu.edu.vn trả 404).

## Nguồn bổ sung cho bồn sông Hồng (R6)

Tải ngày 14/11/2026 từ kho của Hiệp hội Địa nhiệt Quốc tế (IGA), qua hồ sơ trong Conference Papers Database của Stanford. Đã đối chiếu tác giả, tên bài, hội nghị ở trang đầu.

| Tệp | Nguồn tải | Nội dung | SHA-256 |
| --- | --- | --- | --- |
| tran-2020-quynhphu-hungha-WGC2020-11091.pdf | https://worldgeothermal.org/pdf/IGAstandard/WGC/2020/11091.pdf (hồ sơ: pangea.stanford.edu/ERE/db/IGAstandard/record_detail.php?id=34448) | Tran Trong Thang, Vu Van Tich, Pham Xuan Anh, Hoang Van Hiep, "Quynh Phu – Hung Ha Geothermal System in Red River Delta, Vietnam: Geothermal Potential and Conceptual Model", Proceedings World Geothermal Congress 2020+1, Reykjavik; 10 trang | 2aaccdc6e6b7d4bf16e8c3f8c648804f73b9b2b3e9416324d931c99bd3f98b9b |
| tran-2018-egs-red-river-AGS12-028.pdf | https://worldgeothermal.org/pdf/IGAstandard/Asian/2018/028_thang.pdf (hồ sơ: pangea.stanford.edu/ERE/db/IGAstandard/record_detail.php?id=28872) | Tran Trong Thang et al., "Estimate of Enhanced Geothermal System (EGS) Potential in Mainland Red River Basin, Vietnam", Proceedings 12th Asian Geothermal Symposium, Daejeon, 10–12/11/2018; 5 trang | f89f0c2995477de4d0d34cb527336148f22e0cffe4e0106b66b0aad991c95e0a |

Còn lại trong danh sách công trình của luận án Trần Trọng Thắng (2021) chưa tải: "General assessment for potential of ground source heatpump installation in the Red River delta" (Grand Renewable Energy 2018, Yokohama) và "An Overview on Geothermal Potential Assessment and Geothermal Development in Vietnam" (WGC 2020). Hồ sơ bài tổng quan trong cơ sở dữ liệu IGA chưa tìm thấy bằng truy vấn theo tên tác giả.

## Nguồn bổ sung: đánh giá riêng từng điểm (R5, R6)

Tải ngày 14/11/2026 từ kho của Hiệp hội Địa nhiệt Quốc tế (IGA), qua hồ sơ trong Conference Papers Database của Stanford. Đã đối chiếu tác giả, tên bài, hội nghị ở trang đầu.

| Tệp | Nguồn tải | Nội dung | SHA-256 |
| --- | --- | --- | --- |
| hung-2008-bang-AGS8-8_14.pdf | https://worldgeothermal.org/pdf/IGAstandard/Asian/2008/8_14_hung.pdf (IGA 7070) | Nguyen Tien Hung, Shigetaka Nakanishi, Shigeo Tezuka, "Overview of Geothermal Resource Evaluation of Bang – Le Thuy – Quang Binh", Proc. 8th Asian Geothermal Symposium, 9–10/12/2008; 6 trang | 97752bb1bc3063a1fd2503d083ed5c5b4e1dfc369aede7ac7c67155dc4fb84e1 |
| cuong-2008-bang-AGS8-8_08.pdf | https://worldgeothermal.org/pdf/IGAstandard/Asian/2008/8_08_cuong.pdf (IGA 7064) | Nguyen Thac Cuong, Nguyen Tuan Anh, "Assessments Geothermal Potential of Bang Area, Quang Binh Province", Proc. 8th Asian Geothermal Symposium, 2008; 4 trang | 2154a9b54cc02a47590feca080627cdba40639fe792e99661a902c41d05b1c90 |
| tran-nguyen-2020-overview-WGC2020-01081.pdf | https://worldgeothermal.org/pdf/IGAstandard/WGC/2020/01081.pdf (IGA 34447) | Tran Trong Thang, Nguyen Thac Cuong, "An Overview on Geothermal Potential Assessment and Geothermal Development in Vietnam", WGC 2020+1; 15 trang | f6c9c35920fb72b996fe7f90fb9764eea4805f8dba1a92c1dd184a113481afde |
| doan-2010-hanoi-basin-WGC2010-1609.pdf | https://worldgeothermal.org/pdf/IGAstandard/WGC/2010/1609.pdf (IGA 6327) | Doan Van Tuyen, Dinh Van Toan, Trinh Viet Bac, Pham Huy Giao, "The Geothermal Resources and Potential in Hanoi Basin, Vietnam", WGC 2010, Bali; 5 trang | 8df2d7e0d448beaf5483aa88b24906f274f1cab79b6354a9d70723ff2a15dd0b |
| nguyen-2020-mid-vietnam-WGC2020-16019.pdf | https://worldgeothermal.org/pdf/IGAstandard/WGC/2020/16019.pdf (IGA 33954) | Nguyen Tien Hung et al., "Characteristics of Geothermal Resources in the Mid Part of Vietnam", WGC 2020+1; 11 trang | 638bc53a3b7f081ab0194e1a2eee2c680b495fec3735d6c8e29ade3f4c282be0 |

Ba bài khác của cơ sở dữ liệu IGA đã tải về `results/nguon-tinh-the-tich/tai-ve/iga-vn/` nhưng chưa chép vào `data/` và chưa đọc kỹ: Mộ Đức (WGC 2000, mã 3780; thể tích tầng chứa khoảng 45 km3 suy theo mỏ Brady của Hoa Kỳ, công suất khoảng 20 MWe), Hội Vân (WGC 2000, mã 3833; Asian 2011, mã 8409), Thạch Trụ (WGC 1995, mã 4616). Không tải được bản toàn văn của hai hồ sơ không có liên kết PDF (mã 16846 và 17146).
