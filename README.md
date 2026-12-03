# Giáo trình Trading – Orders & Positions trên MXPro

Website giáo trình tự học và đào tạo nghiệp vụ **Sổ lệnh (Orders)** và **Quản lý vị thế (Positions)** trên ứng dụng **MXPro**, được sinh tự động từ bộ 10 file Markdown trong `docs/trading-education/`.

## Cấu trúc thư mục

- `docs/trading-education/` — 10 chương Markdown nguồn (`00_TONG_QUAN.md` → `09_BAI_TAP_VA_CHEAT_SHEET.md`).
- `docs/trading-education-html/` — Website học tập tĩnh (HTML/CSS/JS).
- `build_education_site.py` — Script Python chuẩn để build lại toàn bộ website từ Markdown.
- `.github/workflows/deploy-pages.yml` — Workflow tự động build và deploy lên GitHub Pages mỗi khi push lên `main`.

## Cập nhật nội dung & Build cục bộ

1. Chỉnh sửa nội dung trong `docs/trading-education/`.
2. Chạy lệnh:
   ```bash
   python3 build_education_site.py
   ```
3. Mở `docs/trading-education-html/index.html` để xem trước hoặc `git push` để GitHub Pages tự động cập nhật.
