# Phản biện: Vì sao nghiên cứu tăng sáng RGB thay vì camera hồng ngoại?

## Slide 1 — Khảo sát các phương pháp

- deepNIR (2022), GAN tạo NIR: https://www.mdpi.com/1424-8220/22/13/4721 — khảo sát.
- Ishizu et al. (2023), grayscale, gamma, infrared illumination mask: https://doi.org/10.1109/CANDARW60564.2023.00069 — thử ảnh với mask xấp xỉ, không có AP toàn test.
- Ensemble Learning (2025), gradient boosting: https://www.mdpi.com/2313-433x/11/7/206 — khảo sát.
- Pix2Next (2025), vision foundation model cho RGB-to-NIR: https://github.com/Yonsei-STL/pix2next — đánh giá cả RANUS và IDD-AW trên LOD Test-400.

Ảnh minh họa: 02_Qualitative/pix2next_lod_0003_large.jpg.

## Slide 2 — Detector cố định

| Input | AP50–95 (%) | AP50 (%) |
|---|---:|---:|
| Raw dark | 23.28 | 36.15 |
| Grayscale | 20.82 | 32.38 |
| Gamma | 32.76 | 50.07 |
| CLAHE | 32.85 | 49.97 |
| E5 Mono proxy | 33.56 | 50.33 |
| Pix2Next RANUS Dark | 10.88 | 18.95 |
| Pix2Next IDD-AW Dark | 0.99 | 1.74 |
| Final FRU (seed 42, historical) | 50.24 | 74.84 |

Biểu đồ: 01_Slides/slide_1_frozen_dark.png. FRU cao hơn E5 16.68 điểm phần trăm AP50–95. Pix2Next có resize 256×256; không tách riêng ảnh hưởng của resize và chuyển đổi modality. Dùng số từ đợt E5 đầy đủ (e5_full.json), không trộn với pilot monochrome trước đó.

## Slide 3 — Detector adaptation

| Pipeline | AP50–95 (%) | AP50 (%) |
|---|---:|---:|
| E5 Mono / frozen | 33.56 | 50.33 |
| E6 Mono / retrained | 50.04 | 75.16 |
| E3 Raw dark / retrained | 50.24 | 75.48 |
| Final FRU / frozen | 50.24 | 74.84 |

Biểu đồ: 01_Slides/slide_2_e6_adaptation.png. E6 cao hơn E5 16.48 điểm phần trăm. E6 là một run, cấu hình proxy chọn từ E5 Test, checkpoint chọn theo validation fitness. Số E6 lấy từ báo cáo đã lưu 01_Slides/lod_e5_e6.pdf; gói này không có checkpoint hay JSON gốc riêng của E6.

## Câu trả lời hội đồng

Camera hồng ngoại có thể là giải pháp phù hợp trong môi trường thiếu sáng. Nhóm đã khảo sát và thử nghiệm các phương pháp tạo NIR từ RGB, kể cả Pix2Next, đồng thời thử huấn luyện lại detector trên ảnh monochrome proxy. Mục tiêu của FRU là cải thiện nhận diện trên camera RGB hiện có, giữ nguyên detector. Kết quả thực nghiệm trên LOD cho thấy FRU đạt AP cao hơn các proxy khi detector được giữ cố định.

Không khẳng định FRU tốt hơn hoặc nhanh hơn camera hồng ngoại thật: nhóm không có dữ liệu NIR đo trực tiếp từ cảm biến. Các bảng trên là đánh giá proxy từ RGB, không phải benchmark camera IR.

## Nội dung gói

- 01_Slides: biểu đồ PNG, SVG, PDF và PDF tổng hợp.
- 02_Qualitative: ảnh minh họa và trường hợp thất bại.
- 03_Results: JSON E5, bảng tham chiếu E0–E4.
- 04_Literature: ghi chú nguồn và phương pháp.
- 05_Source: source LaTeX và code vẽ biểu đồ lưu từ dự án; các script giữ nguyên đường dẫn phụ thuộc lịch sử, không phải bộ chạy độc lập.
