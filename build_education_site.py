#!/usr/bin/env python3
"""
Build the MXPro Trading Education static Learning Platform directly from
the Markdown source files in docs/trading-education/.

Usage:
    python3 build_education_site.py
"""

from __future__ import annotations

import html
import json
import re
import shutil
import unicodedata
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
MD_DIR = ROOT / "docs" / "trading-education"
IMG_SRC_DIR = MD_DIR / "images"
OUT_DIR = ROOT / "docs" / "trading-education-html"
CHAPTERS_OUT_DIR = OUT_DIR / "chapters"
JS_OUT_DIR = OUT_DIR / "assets" / "js"
IMG_OUT_DIR = OUT_DIR / "assets" / "images"

CHAPTERS = [
    {
        "file": "00_TONG_QUAN.md",
        "id": "00-tong-quan",
        "num": "00",
        "short_title": "Tổng quan",
        "time": "10 phút",
        "desc": "Bức tranh toàn cảnh 6 bước giao dịch, 3 nhãn thông tin và 4 chân lý cốt lõi.",
    },
    {
        "file": "01_KIEN_THUC_TRADING.md",
        "id": "01-kien-thuc-trading",
        "num": "01",
        "short_title": "Kiến thức Trading",
        "time": "25 phút",
        "desc": "Trading từ con số 0: Hợp đồng, Buy/Sell, Long/Short/Flat, Order – Fill – Position, Ký quỹ và P&L.",
    },
    {
        "file": "02_SO_LENH_ORDERS.md",
        "id": "02-so-lenh-orders",
        "num": "02",
        "short_title": "Sổ lệnh (Orders)",
        "time": "30 phút",
        "desc": "Sổ lệnh dạng thẻ trên ảnh thật: chip lọc, KL đã khớp/đã đặt, dòng Giá, Giá dừng, trạng thái và 4 loại lệnh.",
    },
    {
        "file": "03_QUAN_LY_VI_THE.md",
        "id": "03-quan-ly-vi-the",
        "num": "03",
        "short_title": "Quản lý vị thế (Positions)",
        "time": "30 phút",
        "desc": "Bảng Vị thế mở trên ảnh thật: Giá mua, Thị giá, chữ M/B, màu theo lãi/lỗ, Tổng giá trị vốn và đóng vị thế.",
    },
    {
        "file": "04_MOI_QUAN_HE_ORDERS_POSITIONS.md",
        "id": "04-moi-quan-he-orders-positions",
        "num": "04",
        "short_title": "Orders – Fills – Positions",
        "time": "25 phút",
        "desc": "Trọng tâm giáo trình: đọc hai ảnh thật cạnh nhau, dòng chảy Orders → Fills → Positions và ví dụ 7 bước.",
    },
    {
        "file": "05_MXPRO_THUC_TE.md",
        "id": "05-mxpro-thuc-te",
        "num": "05",
        "short_title": "Cách MXPro vận hành",
        "time": "20 phút",
        "desc": "Bản đồ 2 khu vực chính trên MXPro, quy trình đóng vị thế, MXV/ACM vs Futures và phạm vi tính năng.",
    },
    {
        "file": "06_TINH_HUONG_THUC_TE.md",
        "id": "06-tinh-huong-thuc-te",
        "num": "06",
        "short_title": "16 Tình huống thực tế",
        "time": "30 phút",
        "desc": "16 Case Study nghiệp vụ thực tế có bảng Trước – Sau thao tác và bài học cần ghi nhớ.",
    },
    {
        "file": "07_TRANG_THAI_VA_THUAT_NGU.md",
        "id": "07-trang-thai-va-thuat-ngu",
        "num": "07",
        "short_title": "Trạng thái & Thuật ngữ",
        "time": "15 phút",
        "desc": "Bảng tra cứu 11 trạng thái lệnh, 4 mức rủi ro tài khoản, 5 hiệu lực lệnh và từ điển Anh – Việt.",
    },
    {
        "file": "08_SEMINAR.md",
        "id": "08-seminar",
        "num": "08",
        "short_title": "Kịch bản Seminar & Q&A",
        "time": "30 phút",
        "desc": "Kịch bản trình bày tự nhiên 55 phút và bộ 12 câu hỏi thường gặp kèm đáp án mẫu.",
    },
    {
        "file": "09_BAI_TAP_VA_CHEAT_SHEET.md",
        "id": "09-bai-tap-va-cheat-sheet",
        "num": "09",
        "short_title": "Ôn tập & Cheat Sheet",
        "time": "20 phút",
        "desc": "20 câu trắc nghiệm tương tác có giải thích, 10 tự luận, 10 bài tập tình huống và Cheat Sheet 1 trang.",
    },
]

CASE_CATEGORIES = {
    1: ("open", "Mở vị thế"),
    2: ("open", "Mở vị thế"),
    3: ("open", "Mở vị thế"),
    4: ("modify", "Sửa / Hủy lệnh"),
    5: ("modify", "Sửa / Hủy lệnh"),
    6: ("modify", "Sửa / Hủy lệnh"),
    7: ("close", "Đóng vị thế"),
    8: ("close", "Đóng vị thế"),
    9: ("close", "Đóng vị thế"),
    10: ("close", "Đóng vị thế"),
    11: ("risk", "Rủi ro & Đặc thù MXPro"),
    12: ("risk", "Rủi ro & Đặc thù MXPro"),
    13: ("risk", "Rủi ro & Đặc thù MXPro"),
    14: ("close", "Đóng vị thế"),
    15: ("risk", "Rủi ro & Đặc thù MXPro"),
    16: ("risk", "Rủi ro & Đặc thù MXPro"),
}


def slugify(text: str) -> str:
    clean = strip_md(text)
    clean = clean.replace("đ", "d").replace("Đ", "d")
    norm = unicodedata.normalize("NFD", clean)
    ascii_str = "".join(ch for ch in norm if unicodedata.category(ch) != "Mn")
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", ascii_str.lower()).strip("-")
    return slug or "section"


def strip_md(text: str) -> str:
    t = re.sub(r"<[^>]+>", " ", text)
    t = re.sub(r"\$\$(.*?)\$\$", r"\1", t)
    t = re.sub(r"\$(.*?)\$", r"\1", t)
    t = re.sub(r"`([^`]+)`", r"\1", t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"\1", t)
    t = re.sub(r"\*([^*]+)\*", r"\1", t)
    t = re.sub(r"\s+", " ", t).strip()
    return t


def render_math_expr(expr: str) -> str:
    """Convert simple LaTeX math from the Markdown docs into clean semantic HTML."""
    s = expr.strip()

    # Replace \text{...} and \mathbf{...}
    def repl_text(m: re.Match[str]) -> str:
        return html.escape(m.group(1))

    def repl_bold(m: re.Match[str]) -> str:
        return f"<strong>{html.escape(m.group(1))}</strong>"

    # Extract \frac{num}{den} iteratively (handles non-nested braces)
    def replace_fracs(text: str) -> str:
        out = text
        pattern = re.compile(r"\\frac\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}")
        while True:
            m = pattern.search(out)
            if not m:
                break
            num = render_math_expr(m.group(1))
            den = render_math_expr(m.group(2))
            frac_html = f'<span class="math-frac"><span class="math-num">{num}</span><span class="math-den">{den}</span></span>'
            out = out[: m.start()] + "\x00FRAC" + frac_html + "FRAC\x00" + out[m.end() :]
        return out

    s = replace_fracs(s)

    # Split around preserved FRAC tokens so we safely escape the rest
    parts = re.split(r"(\x00FRAC.*?FRAC\x00)", s)
    rendered_parts: list[str] = []
    for part in parts:
        if part.startswith("\x00FRAC") and part.endswith("FRAC\x00"):
            rendered_parts.append(part[5:-5])
            continue
        p = part
        # Temporarily protect \text{} and \mathbf{}
        tokens: list[str] = []

        def hold(val: str) -> str:
            idx = len(tokens)
            tokens.append(val)
            return f"\x01TOK{idx}\x01"

        p = re.sub(r"\\mathbf\{([^}]*)\}", lambda m: hold(repl_bold(m)), p)
        p = re.sub(r"\\text\{([^}]*)\}", lambda m: hold(repl_text(m)), p)
        p = html.escape(p)
        p = (
            p.replace(r"\times", "×")
            .replace(r"\approx", "≈")
            .replace(r"\le", "≤")
            .replace(r"\ge", "≥")
            .replace(r"\neq", "≠")
            .replace(r"\pm", "±")
        )
        for idx, val in enumerate(tokens):
            p = p.replace(f"\x01TOK{idx}\x01", val)
        rendered_parts.append(p)

    return "".join(rendered_parts)


def render_inline(text: str) -> str:
    """Render inline Markdown (code, math, bold, italic, semantic badges, <br/>)."""
    tokens: list[str] = []

    def hold(val: str) -> str:
        idx = len(tokens)
        tokens.append(val)
        return f"\x02INL{idx}\x02"

    # Preserve <br/> tags from Markdown tables
    s = re.sub(r"<br\s*/?>", lambda _: hold("<br>"), text)

    # Inline math $...$
    s = re.sub(
        r"\$([^$\n]+?)\$",
        lambda m: hold(f'<span class="math-inline">{render_math_expr(m.group(1))}</span>'),
        s,
    )

    # Inline code `...`
    def repl_code(m: re.Match[str]) -> str:
        code_text = m.group(1)
        if code_text == "[CẦN XÁC MINH]":
            return hold('<span class="info-badge info-badge-c">Cần xác minh</span>')
        if re.fullmatch(r"M\d+", code_text):
            return hold(f'<span class="status-pill pill-long">{html.escape(code_text)}</span>')
        if re.fullmatch(r"B\d+", code_text):
            return hold(f'<span class="status-pill pill-short">{html.escape(code_text)}</span>')
        return hold(f"<code>{html.escape(code_text)}</code>")

    s = re.sub(r"`([^`]+)`", repl_code, s)

    # Escape HTML in remaining prose
    s = html.escape(s)

    # Highlight the 3 classification labels cleanly
    s = s.replace(
        "**(MXPro thực tế):**",
        hold('<span class="info-badge info-badge-b">MXPro thực tế</span>'),
    )
    s = s.replace(
        "*(Kiến thức nền)*",
        hold('<span class="info-badge info-badge-a">Kiến thức nền</span>'),
    )
    s = re.sub(
        r"\*\(Kiến thức nền — ([^)]+)\)\*",
        lambda m: hold(f'<span class="info-badge info-badge-a">Kiến thức nền • {m.group(1)}</span>'),
        s,
    )
    s = s.replace(
        "*Chưa xác minh được từ hệ thống MXPro*",
        hold('<span class="info-badge info-badge-c">Chưa xác minh được từ hệ thống MXPro</span>'),
    )

    # Bold **...**
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    # Italic *...*
    s = re.sub(r"(?<!\*)\*([^*]+?)\*(?!\*)", r"<em>\1</em>", s)

    for idx, val in enumerate(tokens):
        s = s.replace(f"\x02INL{idx}\x02", val)

    return s


def style_status_cell(cell_html: str) -> str:
    """Add tasteful semantic pills for order statuses and account risk levels."""
    plain = strip_md(cell_html)
    pill_map = {
        "Chờ khớp": "pill-info",
        "Khớp 1 phần": "pill-warning",
        "Khớp hết": "pill-success",
        "Đã huỷ": "pill-neutral",
        "Từ chối": "pill-danger",
        "Chờ gửi": "pill-neutral",
        "Đã gửi": "pill-neutral",
        "Chờ hủy": "pill-warning",
        "Chờ sửa": "pill-warning",
        "Đã sửa": "pill-info",
        "Lệnh treo": "pill-info",
        "An toàn": "pill-success",
        "Cảnh báo": "pill-warning",
        "Hủy lệnh": "pill-warning",
        "Thanh lý": "pill-danger",
    }
    if plain in pill_map:
        return f'<span class="status-pill {pill_map[plain]}">{html.escape(plain)}</span>'
    return cell_html


def parse_table_rows(lines: list[str]) -> tuple[list[str], list[str], list[list[str]]]:
    def split_row(row: str) -> list[str]:
        row = row.strip()
        if row.startswith("|"):
            row = row[1:]
        if row.endswith("|"):
            row = row[:-1]
        return [c.strip() for c in row.split("|")]

    headers = split_row(lines[0])
    align_raw = split_row(lines[1])
    aligns: list[str] = []
    for cell in align_raw:
        if cell.startswith(":") and cell.endswith(":"):
            aligns.append("center")
        elif cell.endswith(":"):
            aligns.append("right")
        else:
            aligns.append("left")
    rows = [split_row(line) for line in lines[2:] if line.strip()]
    return headers, aligns, rows


def render_table(
    lines: list[str],
    table_id: str | None = None,
    filter_placeholder: str | None = None,
    highlight_status_col: int | None = None,
) -> str:
    headers, aligns, rows = parse_table_rows(lines)
    th_html = []
    for idx, h in enumerate(headers):
        al = aligns[idx] if idx < len(aligns) else "left"
        style = f' style="text-align:{al}"' if al != "left" else ""
        th_html.append(f"<th{style}>{render_inline(h)}</th>")

    tr_html = []
    for row in rows:
        tds = []
        for idx, cell in enumerate(row):
            al = aligns[idx] if idx < len(aligns) else "left"
            style = f' style="text-align:{al}"' if al != "left" else ""
            rendered = render_inline(cell)
            if highlight_status_col is not None and idx == highlight_status_col:
                rendered = style_status_cell(rendered)
            tds.append(f"<td{style}>{rendered}</td>")
        tr_html.append("<tr>" + "".join(tds) + "</tr>")

    id_attr = f' id="{table_id}"' if table_id else ""
    prefix = ""
    if table_id and filter_placeholder:
        prefix = (
            f'<div class="table-filter-row">'
            f'<input type="text" class="table-filter-input" data-filter-table="{table_id}" placeholder="{html.escape(filter_placeholder)}">'
            f'<span class="table-filter-count" data-filter-count="{table_id}">{len(rows)}/{len(rows)} mục</span>'
            f"</div>"
        )

    return (
        f'{prefix}<div class="table-wrap"><table{id_attr}>'
        f"<thead><tr>{''.join(th_html)}</tr></thead>"
        f"<tbody>{''.join(tr_html)}</tbody>"
        f"</table></div>"
    )


def render_flow_explorer_widget() -> str:
    """Interactive 6-step business flow widget grounded directly in 00_TONG_QUAN.md."""
    steps = [
        {
            "num": "Bước 1",
            "name": "Chọn Hợp đồng",
            "title": "1. Chọn Tiểu khoản & Mã hợp đồng",
            "action": "Chọn đúng tiểu khoản (MXV, ACM hoặc Futures) và đúng mã hợp đồng kèm kỳ hạn muốn giao dịch.",
            "orders": "Chưa có lệnh nào được gửi.",
            "positions": "Flat (0) — Chưa nắm giữ hợp đồng.",
            "takeaway": "Nhầm mã hợp đồng hoặc nhầm kỳ hạn là một trong những lỗi phổ biến nhất của người mới.",
        },
        {
            "num": "Bước 2",
            "name": "Đặt Lệnh",
            "title": "2. Đặt Lệnh (Order)",
            "action": "Chọn chiều Mua/Bán, loại lệnh (MARKET, LIMIT, STOP, STOP-LIMIT), khối lượng, giá, hiệu lực lệnh và nhập PIN.",
            "orders": "Xuất hiện lệnh mới ở trạng thái Chờ khớp (hoặc Từ chối nếu không hợp lệ).",
            "positions": "Vẫn Flat (0) nếu lệnh chưa khớp!",
            "takeaway": "Đặt lệnh (Order) chưa tạo ra Vị thế (Position). Lệnh mới chỉ là yêu cầu gửi đi.",
        },
        {
            "num": "Bước 3",
            "name": "Khớp Lệnh",
            "title": "3. Khớp Lệnh (Fill / Execution)",
            "action": "Thị trường có đối ứng phù hợp → Sàn thực hiện khớp một phần (Khớp 1 phần) hoặc toàn bộ (Khớp hết).",
            "orders": "Cập nhật Khối lượng đã khớp và Giá khớp bình quân; phần dư (nếu có) tiếp tục nằm chờ.",
            "positions": "Ngay lập tức hình thành hoặc thay đổi theo đúng phần đã khớp!",
            "takeaway": "Một lệnh có thể khớp làm nhiều lần (nhiều Fill). Khớp bao nhiêu thì Vị thế sinh ra ngay bấy nhiêu.",
        },
        {
            "num": "Bước 4",
            "name": "Vị thế mở",
            "title": "4. Hình thành Vị thế (Position)",
            "action": "Kiểm tra hợp đồng thực sự đang nắm giữ tại tab Vị thế mở trên MXPro.",
            "orders": "Lệnh khớp hết đã xong; nếu lệnh chỉ khớp 1 phần thì phần dư vẫn đang chờ trên Sổ lệnh.",
            "positions": "Hiển thị cột KL gồm chữ M (Long) hoặc B (Short) + số hợp đồng, màu chữ đi theo Lãi/Lỗ, kèm cột Giá mua (giá bình quân).",
            "takeaway": "Hủy lệnh đang Khớp 1 phần chỉ hủy phần chưa khớp — không bao giờ làm mất vị thế đã hình thành.",
        },
        {
            "num": "Bước 5",
            "name": "Quản lý Vị thế",
            "title": "5. Theo dõi Lãi/Lỗ, Ký quỹ & Khối lượng khả dụng",
            "action": "Theo dõi Thị giá, Lãi/Lỗ tạm tính (Unrealized P&L), Tổng giá trị vốn (ký quỹ yêu cầu) và 4 mức rủi ro tài khoản.",
            "orders": "Các lệnh chờ đối ứng (nếu có) sẽ khóa tương ứng khối lượng đóng được.",
            "positions": "Lãi/Lỗ tạm tính nhảy liên tục theo Thị giá (chưa phải tiền đã chốt sổ).",
            "takeaway": "Ký quỹ KHÔNG PHẢI là mức lỗ tối đa. Lãi tạm tính chưa phải tiền đã bỏ túi.",
        },
        {
            "num": "Bước 6",
            "name": "Đóng Vị thế",
            "title": "6. Đóng Vị thế & Xác nhận Flat hoàn toàn",
            "action": "Thực hiện giao dịch đối ứng (đóng 1 dòng hoặc Đóng tất cả / sửa số lượng đóng một phần) trên Vị thế mở.",
            "orders": "Kiểm tra Sổ lệnh đảm bảo không còn lệnh Chờ khớp, Khớp 1 phần hay lệnh treo TP/SL.",
            "positions": "Hết dòng vị thế khi đóng hết (Flat); Lãi/Lỗ đã thực hiện (Realized P&L) ghi nhận ở tab Vị thế đóng.",
            "takeaway": "Flat ≠ Hết lệnh chờ! Luôn kiểm tra đủ 3 chỗ: Vị thế mở = 0, Sổ lệnh sạch lệnh chờ, và tab Vị thế đóng.",
        },
    ]

    btns = []
    panels = []
    for i, st in enumerate(steps):
        active_cls = " active" if i == 0 else ""
        btns.append(
            f'<button type="button" class="flow-step-btn{active_cls}" role="tab" aria-selected="{"true" if i == 0 else "false"}">'
            f'<span class="flow-step-num">{st["num"]}</span>'
            f'<span class="flow-step-name">{st["name"]}</span>'
            f"</button>"
        )
        panels.append(
            f'<div class="flow-step-panel{active_cls}">'
            f'<strong style="font-size:0.98rem;color:var(--text-primary);">{st["title"]}</strong>'
            f'<div class="flow-panel-grid">'
            f'<div class="flow-panel-cell"><div class="flow-panel-label">Thao tác / Diễn biến</div>{st["action"]}</div>'
            f'<div class="flow-panel-cell"><div class="flow-panel-label">Trên Sổ lệnh (Orders)</div>{st["orders"]}</div>'
            f'<div class="flow-panel-cell"><div class="flow-panel-label">Trên Vị thế mở (Positions)</div>{st["positions"]}</div>'
            f"</div>"
            f'<div class="flow-panel-takeaway"><strong>Cần nhớ:</strong> {st["takeaway"]}</div>'
            f"</div>"
        )

    return (
        '<div class="flow-explorer" aria-label="Sơ đồ nghiệp vụ 6 bước tương tác">'
        '<div class="flow-explorer-header">'
        '<span class="flow-explorer-title">Sơ đồ tương tác: Chuỗi 6 bước từ Hợp đồng đến Đóng vị thế</span>'
        '<span class="flow-explorer-hint">Bấm từng bước để xem điều gì thay đổi trên Sổ lệnh và Vị thế</span>'
        "</div>"
        f'<div class="flow-steps-track" role="tablist">{"".join(btns)}</div>'
        f'{"".join(panels)}'
        '<div class="flow-explorer-nav">'
        '<button type="button" class="quiz-filter-btn" data-flow-prev>← Bước trước</button>'
        '<button type="button" class="quiz-filter-btn" data-flow-next>Bước tiếp theo →</button>'
        "</div>"
        "</div>"
    )


def render_trade_stepper_widget(title: str, steps: list[dict[str, Any]]) -> str:
    """Render an interactive Orders -> Fills -> Positions step-by-step simulator."""
    pills = []
    slides = []
    for idx, st in enumerate(steps):
        active_cls = " active" if idx == 0 else ""
        pills.append(f'<button type="button" class="stepper-pill{active_cls}">{st["pill"]}</button>')

        total_bar = max(1, st.get("bar_total", 10))
        filled_pct = round((st.get("filled", 0) / total_bar) * 100, 1)
        working_pct = round((st.get("working", 0) / total_bar) * 100, 1)
        cancelled_pct = round((st.get("cancelled", 0) / total_bar) * 100, 1)

        note_cls = "stepper-note warn" if st.get("warn") else "stepper-note"
        pos_pill_cls = st.get("pos_pill_cls", "pill-neutral")
        ord_pill_cls = st.get("ord_pill_cls", "pill-neutral")

        slides.append(
            f'<div class="stepper-slide{active_cls}">'
            f'<div class="stepper-action-bar"><strong>Hành động:</strong> {st["action"]}</div>'
            f'<div class="stepper-panels">'
            f'<div class="stepper-panel">'
            f'<div class="stepper-panel-head"><span class="stepper-panel-title">Sổ lệnh (Orders)</span>'
            f'<span class="status-pill {ord_pill_cls}">{st["ord_status"]}</span></div>'
            f'<div style="font-size:0.86rem;color:var(--text-secondary);">{st["ord_desc"]}</div>'
            f'<div class="stepper-metrics">'
            f'<div class="stepper-metric"><div class="stepper-metric-val">{st["ord_qty"]}</div><div class="stepper-metric-lbl">Khối lượng đặt</div></div>'
            f'<div class="stepper-metric"><div class="stepper-metric-val" style="color:var(--status-success);">{st["filled"]}</div><div class="stepper-metric-lbl">Đã khớp (Fill)</div></div>'
            f'<div class="stepper-metric"><div class="stepper-metric-val" style="color:var(--accent);">{st["working"]}</div><div class="stepper-metric-lbl">Còn chờ</div></div>'
            f"</div>"
            f'<div class="qty-bar-track">'
            f'<div class="qty-bar-filled" style="width:{filled_pct}%"></div>'
            f'<div class="qty-bar-working" style="width:{working_pct}%"></div>'
            f'<div class="qty-bar-cancelled" style="width:{cancelled_pct}%"></div>'
            f"</div>"
            f'<div class="qty-bar-legend">'
            f'<span>● Đã khớp: {st["filled"]}</span>'
            f'<span>● Còn chờ: {st["working"]}</span>'
            + (f'<span>● Đã hủy: {st["cancelled"]}</span>' if st.get("cancelled", 0) > 0 else "")
            + f"</div>"
            f"</div>"
            f'<div class="stepper-panel">'
            f'<div class="stepper-panel-head"><span class="stepper-panel-title">Vị thế mở (Positions)</span>'
            f'<span class="status-pill {pos_pill_cls}">{st["pos_badge"]}</span></div>'
            f'<div class="stepper-metrics" style="grid-template-columns:repeat(2,minmax(0,1fr));margin-top:14px;">'
            f'<div class="stepper-metric"><div class="stepper-metric-val">{st["pos_qty"]}</div><div class="stepper-metric-lbl">Khối lượng vị thế</div></div>'
            f'<div class="stepper-metric"><div class="stepper-metric-val">{st["avg_price"]}</div><div class="stepper-metric-lbl">Giá bình quân</div></div>'
            f"</div>"
            f'<div style="font-size:0.85rem;color:var(--text-secondary);margin-top:10px;line-height:1.5;">{st["pos_desc"]}</div>'
            f"</div>"
            f"</div>"
            f'<div class="{note_cls}">{st["note"]}</div>'
            f"</div>"
        )

    return (
        '<div class="trade-stepper">'
        '<div class="stepper-top">'
        f'<span class="stepper-title">{title}</span>'
        '<div class="stepper-controls">'
        '<button type="button" class="quiz-filter-btn" data-step-prev>← Trước</button>'
        f'<span class="stepper-counter" data-step-counter>Bước 1 / {len(steps)}</span>'
        '<button type="button" class="quiz-filter-btn" data-step-next>Tiếp →</button>'
        "</div>"
        "</div>"
        f'<div class="stepper-pills">{"".join(pills)}</div>'
        f'{"".join(slides)}'
        "</div>"
    )


def get_ch01_mini_stepper() -> str:
    """4-step interactive mini-example directly from 01_KIEN_THUC_TRADING.md Section 3.2."""
    steps = [
        {
            "pill": "1. Ban đầu",
            "action": "Tài khoản chưa có lệnh và chưa có vị thế.",
            "ord_status": "Trống",
            "ord_pill_cls": "pill-neutral",
            "ord_desc": "Chưa có lệnh nào trên Sổ lệnh.",
            "ord_qty": 0,
            "filled": 0,
            "working": 0,
            "cancelled": 0,
            "bar_total": 10,
            "pos_badge": "Flat (0)",
            "pos_pill_cls": "pill-neutral",
            "pos_qty": "0",
            "avg_price": "—",
            "pos_desc": "Không chịu lãi/lỗ khi giá biến động.",
            "note": "<strong>Trạng thái xuất phát:</strong> Cả Sổ lệnh lẫn Vị thế mở đều đang trống.",
        },
        {
            "pill": "2. Đặt Mua 10",
            "action": "Đặt lệnh Mua Giới hạn 10 hợp đồng ở giá 100. Chưa có người bán ở giá 100.",
            "ord_status": "Chờ khớp",
            "ord_pill_cls": "pill-info",
            "ord_desc": "Lệnh Mua 10 @ 100 đang nằm chờ trên sàn.",
            "ord_qty": 10,
            "filled": 0,
            "working": 10,
            "cancelled": 0,
            "bar_total": 10,
            "pos_badge": "Flat (0)",
            "pos_pill_cls": "pill-neutral",
            "pos_qty": "0",
            "avg_price": "—",
            "pos_desc": "Vị thế vẫn là 0 vì chưa có lần khớp nào!",
            "note": "<strong>Ghi nhớ:</strong> Đặt lệnh ≠ Khớp lệnh. Có Order 10 nhưng Position vẫn bằng 0.",
        },
        {
            "pill": "3. Khớp 4",
            "action": "Thị trường có người bán 4 hợp đồng giá 100 → Xảy ra Fill 1 (4 hợp đồng).",
            "ord_status": "Khớp 1 phần",
            "ord_pill_cls": "pill-warning",
            "ord_desc": "Đã khớp 4/10, còn 6 hợp đồng tiếp tục nằm chờ.",
            "ord_qty": 10,
            "filled": 4,
            "working": 6,
            "cancelled": 0,
            "bar_total": 10,
            "pos_badge": "Long 4 (M4)",
            "pos_pill_cls": "pill-long",
            "pos_qty": "Long 4",
            "avg_price": "100",
            "pos_desc": "Ngay lập tức hình thành vị thế Long 4 và bắt đầu chạy lãi/lỗ tạm tính.",
            "note": "<strong>So sánh 3 con số:</strong> Khối lượng đặt = 10 • Đã khớp = 4 (→ Vị thế Long 4) • Còn chờ = 6.",
        },
        {
            "pill": "4. Hủy lệnh",
            "action": "Bạn đổi ý, bấm Hủy lệnh đang Khớp 1 phần trên Sổ lệnh.",
            "ord_status": "Đã huỷ",
            "ord_pill_cls": "pill-neutral",
            "ord_desc": "6 hợp đồng chưa khớp bị hủy bỏ (lịch sử vẫn ghi nhận đã khớp 4/10).",
            "ord_qty": 10,
            "filled": 4,
            "working": 0,
            "cancelled": 6,
            "bar_total": 10,
            "pos_badge": "Long 4 (M4)",
            "pos_pill_cls": "pill-long",
            "pos_qty": "Long 4",
            "avg_price": "100",
            "pos_desc": "Vị thế Long 4 vẫn giữ nguyên — KHÔNG hề biến mất!",
            "note": "<strong>Cảnh báo quan trọng:</strong> Hủy lệnh ≠ Đóng vị thế. Hủy lệnh chỉ xóa 6 hợp đồng chưa khớp.",
            "warn": True,
        },
    ]
    return render_trade_stepper_widget("Mô phỏng trực quan: Đặt Buy 10 → Khớp 4 → Hủy 6 chưa khớp", steps)


def get_ch04_seven_step_stepper() -> str:
    """Full 7-step interactive walkthrough directly from 04_MOI_QUAN_HE_ORDERS_POSITIONS.md Section 3."""
    steps = [
        {
            "pill": "Bước 1",
            "action": "Ban đầu: Tài khoản chưa có vị thế và chưa có lệnh nào.",
            "ord_status": "Chưa có lệnh",
            "ord_pill_cls": "pill-neutral",
            "ord_desc": "Sổ lệnh trống.",
            "ord_qty": 0,
            "filled": 0,
            "working": 0,
            "cancelled": 0,
            "bar_total": 10,
            "pos_badge": "Flat (0)",
            "pos_pill_cls": "pill-neutral",
            "pos_qty": "0",
            "avg_price": "—",
            "pos_desc": "Tài khoản đang Flat (0 hợp đồng).",
            "note": "Điểm khởi đầu sạch: Vị thế = 0, Sổ lệnh = 0.",
        },
        {
            "pill": "Bước 2",
            "action": "Đặt Lệnh #1: Mua 10 hợp đồng (lệnh Giới hạn). Hệ thống tiếp nhận thành công.",
            "ord_status": "Chờ khớp",
            "ord_pill_cls": "pill-info",
            "ord_desc": "Lệnh #1: Mua 10 hợp đồng đang nằm chờ khớp.",
            "ord_qty": 10,
            "filled": 0,
            "working": 10,
            "cancelled": 0,
            "bar_total": 10,
            "pos_badge": "Flat (0)",
            "pos_pill_cls": "pill-neutral",
            "pos_qty": "0",
            "avg_price": "—",
            "pos_desc": "Vị thế vẫn là 0 (Flat) vì chưa có lần khớp nào.",
            "note": "<strong>Điểm mấu chốt:</strong> Đã bấm đặt Mua 10 nhưng chưa có Fill → Vị thế chưa hề thay đổi.",
        },
        {
            "pill": "Bước 3",
            "action": "Lệnh #1 khớp đợt 1: 4 hợp đồng ở giá 100.",
            "ord_status": "Khớp 1 phần",
            "ord_pill_cls": "pill-warning",
            "ord_desc": "Lệnh #1 đã khớp 4/10 @ 100, còn 6 hợp đồng tiếp tục chờ.",
            "ord_qty": 10,
            "filled": 4,
            "working": 6,
            "cancelled": 0,
            "bar_total": 10,
            "pos_badge": "Long 4 (M4)",
            "pos_pill_cls": "pill-long",
            "pos_qty": "Long 4",
            "avg_price": "100.00",
            "pos_desc": "Ngay lập tức hình thành vị thế Long 4 ở giá bình quân 100.00.",
            "note": "<strong>Khớp bao nhiêu, vào Vị thế bấy nhiêu:</strong> Đã khớp = 4 → Long 4; Còn chờ = 6.",
        },
        {
            "pill": "Bước 4",
            "action": "Lệnh #1 khớp tiếp đợt 2: 3 hợp đồng ở giá 102.",
            "ord_status": "Khớp 1 phần",
            "ord_pill_cls": "pill-warning",
            "ord_desc": "Lệnh #1 tổng đã khớp 7/10 (4 @ 100 + 3 @ 102), còn chờ 3.",
            "ord_qty": 10,
            "filled": 7,
            "working": 3,
            "cancelled": 0,
            "bar_total": 10,
            "pos_badge": "Long 7 (M7)",
            "pos_pill_cls": "pill-long",
            "pos_qty": "Long 7",
            "avg_price": "100.86",
            "pos_desc": "Giá bình quân gia quyền = (4 × 100 + 3 × 102) / 7 = 706 / 7 ≈ 100.86.",
            "note": "<strong>Phép tính giá bình quân:</strong> Cộng dồn các lần khớp theo trọng số khối lượng, không lấy trung bình cộng đơn thuần.",
        },
        {
            "pill": "Bước 5",
            "action": "Thấy giá chạy nhanh, bạn bấm Hủy 3 hợp đồng còn lại chưa khớp của Lệnh #1.",
            "ord_status": "Đã huỷ",
            "ord_pill_cls": "pill-neutral",
            "ord_desc": "Lệnh #1 chuyển Đã huỷ (lịch sử ghi nhận đã khớp 7/10, còn chờ = 0).",
            "ord_qty": 10,
            "filled": 7,
            "working": 0,
            "cancelled": 3,
            "bar_total": 10,
            "pos_badge": "Long 7 (M7)",
            "pos_pill_cls": "pill-long",
            "pos_qty": "Long 7",
            "avg_price": "100.86",
            "pos_desc": "Vị thế Long 7 vẫn giữ nguyên 100% — không hề biến mất!",
            "note": "<strong>Điểm dễ nhầm nhất:</strong> Hủy lệnh chỉ bỏ 3 hợp đồng chưa khớp. 7 hợp đồng đã khớp vẫn đang là vị thế mở Long 7.",
            "warn": True,
        },
        {
            "pill": "Bước 6",
            "action": "Giá tăng lên 105 → Đặt Lệnh #2: Bán 5 hợp đồng để đóng bớt, nhưng thị trường mới khớp 2 @ 105.",
            "ord_status": "Khớp 1 phần",
            "ord_pill_cls": "pill-warning",
            "ord_desc": "Lệnh #2 (Bán 5): Đã khớp 2 @ 105, còn 3 đang chờ bán trên Sổ lệnh.",
            "ord_qty": 5,
            "filled": 2,
            "working": 3,
            "cancelled": 0,
            "bar_total": 5,
            "pos_badge": "Long 5 (M5)",
            "pos_pill_cls": "pill-long",
            "pos_qty": "Long 5",
            "avg_price": "100.86",
            "pos_desc": "Vị thế giảm từ 7 xuống 5 (2 hợp đồng đóng chốt lãi thực hiện +4.14/đv trước phí). Khả dụng để đóng bị giảm do 3 chờ bán!",
            "note": "<strong>Cảnh báo quan trọng:</strong> Lệnh #2 vẫn đang treo 3 hợp đồng chờ bán! Phải xử lý 3 hợp đồng chờ này trước khi đóng sạch 5 hợp đồng.",
            "warn": True,
        },
        {
            "pill": "Bước 7",
            "action": "Hủy 3 hợp đồng đang chờ của Lệnh #2, sau đó đóng tiếp 5 hợp đồng còn lại (Lệnh #3 khớp đủ 5 @ 104).",
            "ord_status": "Khớp hết",
            "ord_pill_cls": "pill-success",
            "ord_desc": "Lệnh #2: Đã huỷ (2/5) • Lệnh #3: Khớp hết (5/5 @ 104). Không còn lệnh chờ nào.",
            "ord_qty": 5,
            "filled": 5,
            "working": 0,
            "cancelled": 0,
            "bar_total": 5,
            "pos_badge": "Flat (0)",
            "pos_pill_cls": "pill-neutral",
            "pos_qty": "0",
            "avg_price": "—",
            "pos_desc": "Vị thế giảm 5 − 5 = 0 (Flat). Tab Vị thế đóng ghi nhận đủ tổng 7 hợp đồng tất toán.",
            "note": "<strong>Hoàn tất an toàn:</strong> Đã hủy lệnh chờ trước khi đóng nốt 5 hợp đồng → tránh đặt vượt khối lượng (3 + 5 = 8 > 5) gây mở ngược Short 3!",
        },
    ]
    return render_trade_stepper_widget("Mô phỏng tương tác 7 bước: Từ Flat → M7 → Đóng sạch về Flat", steps)


IMAGE_ANNOTATIONS: dict[str, list[dict[str, str]]] = {
    "so-lenh.png": [
        {"num": "1", "top": "7%", "left": "70%", "label": "① Thanh trên: 21:35, tiểu khoản ACM, chuông 99+"},
        {"num": "2", "top": "14.5%", "left": "91%", "label": "② Thanh tab Quản lý: Sổ lệnh đang chọn"},
        {"num": "3", "top": "20%", "left": "91%", "label": "③ Dãy chip trạng thái (cuộn ngang)"},
        {"num": "4", "top": "25%", "left": "50%", "label": "④ Hàng thao tác: Bộ lọc & Hủy tất cả"},
        {"num": "5", "top": "43%", "left": "91%", "label": "⑤ Danh sách thẻ lệnh (3 thẻ PL1NYF27)"},
        {"num": "6", "top": "90%", "left": "91%", "label": "⑥ Thanh điều hướng dưới: Quản lý đang chọn"},
    ],
    "vi-the-mo.png": [
        {"num": "1", "top": "7%", "left": "70%", "label": "① Thanh trên: 21:35, tiểu khoản ACM, chuông 99+"},
        {"num": "2", "top": "14.5%", "left": "91%", "label": "② Thanh tab Quản lý: Vị thế mở đang chọn"},
        {"num": "3", "top": "23%", "left": "91%", "label": "③ Thẻ Tổng giá trị vốn & tổng Lãi/Lỗ tạm tính"},
        {"num": "4", "top": "31%", "left": "50%", "label": "④ Hàng thao tác: Bộ lọc & Đóng tất cả"},
        {"num": "5", "top": "35.5%", "left": "91%", "label": "⑤ Tiêu đề bảng 5 cột: Mã HĐ, Giá mua, Thị giá, KL, Lãi/Lỗ"},
        {"num": "6", "top": "40%", "left": "10%", "label": "⑥ Dòng dữ liệu PL1NYF27 (B6 đang lãi) & nút đóng"},
        {"num": "7", "top": "90%", "left": "91%", "label": "⑦ Thanh điều hướng dưới: Quản lý đang chọn"},
    ],
}


def render_ui_figure(alt: str, rel_src: str) -> str:
    """Render a real MXPro UI screenshot with optional numbered callout pins and click-to-zoom."""
    filename = Path(rel_src).name
    img_src = f"../assets/images/{filename}"
    is_phone = filename in ("so-lenh.png", "vi-the-mo.png")
    fig_cls = "ui-figure ui-figure-phone" if is_phone else "ui-figure ui-figure-crop"
    pins = IMAGE_ANNOTATIONS.get(filename, [])

    pins_html = ""
    toggle_btn_html = ""
    if pins:
        pin_spans = "".join(
            f'<span class="ui-pin" style="top:{p["top"]};left:{p["left"]};" '
            f'title="{html.escape(p["label"])}" aria-label="{html.escape(p["label"])}">{p["num"]}</span>'
            for p in pins
        )
        pins_html = f'<div class="ui-pins-layer">{pin_spans}</div>'
        toggle_btn_html = (
            '<button type="button" class="ui-figure-btn" data-toggle-pins aria-pressed="true">'
            "Ẩn chú thích số</button>"
        )

    escaped_alt = html.escape(alt)
    badge_text = "Giao diện MXPro" if is_phone else "Chi tiết giao diện MXPro"

    return (
        f'<figure class="{fig_cls}">'
        f'<div class="ui-figure-toolbar">'
        f'<span class="ui-figure-badge">{badge_text}</span>'
        f'<div class="ui-figure-actions">'
        f"{toggle_btn_html}"
        f'<button type="button" class="ui-figure-btn" data-img-zoom data-img-src="{img_src}" data-img-title="{escaped_alt}">Phóng to ảnh</button>'
        f"</div></div>"
        f'<div class="ui-figure-stage">'
        f'<div class="ui-figure-media">'
        f'<img src="{img_src}" alt="{escaped_alt}" loading="lazy" decoding="async" data-img-zoom data-img-src="{img_src}" data-img-title="{escaped_alt}">'
        f"{pins_html}"
        f"</div></div>"
        f'<figcaption class="ui-figure-caption">{escaped_alt} — <em>Bấm vào ảnh để phóng to xem chi tiết</em></figcaption>'
        f"</figure>"
    )


def render_ch04_side_by_side_widget() -> str:
    """Render both real MXPro screenshots side-by-side for Chapter 04 Section 2."""
    return (
        '<div class="ui-compare-grid" aria-label="So sánh trực tiếp hai màn hình Sổ lệnh và Vị thế mở">'
        '<figure class="ui-figure ui-figure-compare">'
        '<div class="ui-figure-toolbar">'
        '<span class="ui-figure-badge">Tab 1: Sổ lệnh (Orders)</span>'
        '<button type="button" class="ui-figure-btn" data-img-zoom data-img-src="../assets/images/so-lenh.png" data-img-title="Màn Sổ lệnh MXPro, tiểu khoản ACM, 21:35 ngày 08/12/2026">Phóng to</button>'
        "</div>"
        '<div class="ui-figure-stage"><div class="ui-figure-media">'
        '<img src="../assets/images/so-lenh.png" alt="Màn Sổ lệnh MXPro lúc 21:35 ngày 08/12/2026" loading="lazy" decoding="async" data-img-zoom data-img-src="../assets/images/so-lenh.png" data-img-title="Màn Sổ lệnh MXPro, tiểu khoản ACM, 21:35 ngày 08/12/2026">'
        "</div></div>"
        '<figcaption class="ui-figure-caption">Sổ lệnh dạng thẻ: 3 thẻ PL1NYF27 (0/1 Từ chối, 1/1 Khớp hết, 1/1 Khớp hết)</figcaption>'
        "</figure>"
        '<figure class="ui-figure ui-figure-compare">'
        '<div class="ui-figure-toolbar">'
        '<span class="ui-figure-badge">Tab 2: Vị thế mở (Positions)</span>'
        '<button type="button" class="ui-figure-btn" data-img-zoom data-img-src="../assets/images/vi-the-mo.png" data-img-title="Màn Vị thế mở MXPro, tiểu khoản ACM, 21:35 ngày 08/12/2026">Phóng to</button>'
        "</div>"
        '<div class="ui-figure-stage"><div class="ui-figure-media">'
        '<img src="../assets/images/vi-the-mo.png" alt="Màn Vị thế mở MXPro lúc 21:35 ngày 08/12/2026" loading="lazy" decoding="async" data-img-zoom data-img-src="../assets/images/vi-the-mo.png" data-img-title="Màn Vị thế mở MXPro, tiểu khoản ACM, 21:35 ngày 08/12/2026">'
        "</div></div>"
        '<figcaption class="ui-figure-caption">Vị thế mở dạng bảng: PL1NYF27 • Giá mua 1,343.5 • Thị giá 1,342.1 • KL B6 • Lãi +1,129,180</figcaption>'
        "</figure>"
        "</div>"
    )


def parse_markdown_body(
    md_text: str,
    chapter_id: str,
) -> tuple[str, str, list[dict[str, Any]], list[dict[str, Any]]]:
    """
    Parse a chapter Markdown file into:
      - h1_title: str
      - body_html: str
      - toc_items: list[{level, id, title}]
      - search_sections: list[{heading, id, text}]
    """
    lines = md_text.splitlines()
    h1_title = ""
    start_idx = 0
    for idx, line in enumerate(lines):
        if line.startswith("# "):
            h1_title = line[2:].strip()
            start_idx = idx + 1
            break

    body_lines = lines[start_idx:]
    toc_items: list[dict[str, Any]] = []
    used_ids: dict[str, int] = {}

    def make_unique_id(text: str) -> str:
        base = slugify(text)
        count = used_ids.get(base, 0) + 1
        used_ids[base] = count
        return base if count == 1 else f"{base}-{count}"

    # Special structured handling for Chapter 09 (Quiz, Essays, Practice Cases, Cheat Sheet)
    if chapter_id == "09-bai-tap-va-cheat-sheet":
        return parse_chapter_09(h1_title, body_lines, make_unique_id)

    # Special structured handling for Chapter 08 (Seminar + Collapsible Q&A)
    if chapter_id == "08-seminar":
        return parse_chapter_08(h1_title, body_lines, make_unique_id)

    # Special structured handling for Chapter 06 (16 Case Study Cards + Filter Bar)
    if chapter_id == "06-tinh-huong-thuc-te":
        return parse_chapter_06(h1_title, body_lines, make_unique_id)

    body_html, toc_items, search_sections = parse_generic_blocks(
        body_lines, chapter_id, make_unique_id
    )
    return h1_title, body_html, toc_items, search_sections


def parse_generic_blocks(
    lines: list[str],
    chapter_id: str,
    make_unique_id,
) -> tuple[str, list[dict[str, Any]], list[dict[str, Any]]]:
    html_parts: list[str] = []
    toc_items: list[dict[str, Any]] = []
    search_sections: list[dict[str, Any]] = []

    current_heading = ""
    current_id = ""
    current_text_buf: list[str] = []

    def flush_search() -> None:
        if current_heading or current_text_buf:
            txt = " ".join(current_text_buf).strip()
            if txt:
                search_sections.append(
                    {"heading": current_heading or "Mở đầu", "id": current_id, "text": txt}
                )

    i = 0
    n = len(lines)
    in_order_card = False
    ch07_table_idx = 0

    def close_order_card_if_open() -> None:
        nonlocal in_order_card
        if in_order_card:
            html_parts.append("</div>")
            in_order_card = False

    while i < n:
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            i += 1
            continue

        # Horizontal rule
        if re.fullmatch(r"-{3,}", stripped):
            close_order_card_if_open()
            html_parts.append("<hr>")
            i += 1
            continue

        # Standalone Markdown image ![alt](path)
        im = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)$", stripped)
        if im:
            alt_text = im.group(1).strip()
            img_rel = im.group(2).strip()
            html_parts.append(render_ui_figure(alt_text, img_rel))
            i += 1
            continue

        # Display math $$...$$
        if stripped.startswith("$$") and stripped.endswith("$$") and len(stripped) > 4:
            expr = stripped[2:-2].strip()
            html_parts.append(f'<div class="math-block">{render_math_expr(expr)}</div>')
            i += 1
            continue

        # Headings
        hm = re.match(r"^(#{2,4})\s+(.+)$", stripped)
        if hm:
            level = len(hm.group(1))
            raw_title = hm.group(2).strip()
            clean_title = strip_md(raw_title)
            hid = make_unique_id(clean_title)

            if level == 2:
                close_order_card_if_open()
                flush_search()
                current_heading = clean_title
                current_id = hid
                current_text_buf = []
                toc_items.append({"level": 2, "id": hid, "title": clean_title})
            elif level == 3:
                toc_items.append({"level": 3, "id": hid, "title": clean_title})
                if chapter_id == "02-so-lenh-orders":
                    close_order_card_if_open()
                    if re.match(r"^(?:3|8)\.[1-4]\.", clean_title):
                        warn_cls = " order-type-warn" if ("STOP-LIMIT" in clean_title or "Dừng – Giới hạn" in clean_title) else ""
                        html_parts.append(f'<div class="order-type-card{warn_cls}">')
                        in_order_card = True

            html_parts.append(f'<h{level} id="{hid}">{render_inline(raw_title)}</h{level}>')

            # Inject side-by-side real MXPro screenshots in Ch 04 Section 2
            if chapter_id == "04-moi-quan-he-orders-positions" and clean_title.startswith("2. Đặt hai ảnh cạnh nhau"):
                html_parts.append(render_ch04_side_by_side_widget())

            # Inject interactive 7-step simulator right under Ch 04 Section 5 heading
            if chapter_id == "04-moi-quan-he-orders-positions" and (
                clean_title.startswith("5. Ví dụ học 7 bước") or clean_title.startswith("3. Ví dụ xuyên suốt 7 bước")
            ):
                html_parts.append(get_ch04_seven_step_stepper())

            # Inject interactive 6-step flow explorer right under Ch 00 Section 3 heading
            if chapter_id == "00-tong-quan" and clean_title.startswith("3. Sơ đồ tổng quan"):
                html_parts.append(render_flow_explorer_widget())

            i += 1
            continue

        # Fenced code block (including Mermaid)
        if stripped.startswith("```"):
            lang = stripped[3:].strip().lower()
            code_lines: list[str] = []
            i += 1
            while i < n and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            i += 1  # skip closing ```
            code_body = "\n".join(code_lines)
            if lang == "mermaid":
                diag_title = current_heading or "Sơ đồ nghiệp vụ"
                html_parts.append(
                    f'<div class="mermaid-card" data-diagram-title="{html.escape(diag_title)}">'
                    f'<div class="mermaid-toolbar"><span>Sơ đồ nghiệp vụ — {html.escape(diag_title)}</span>'
                    f'<div class="mermaid-actions"><button type="button" class="mermaid-btn" data-mermaid-zoom>Phóng to</button></div></div>'
                    f'<div class="mermaid-stage"><div class="mermaid">{html.escape(code_body)}</div></div>'
                    f"</div>"
                )
            else:
                html_parts.append(
                    f'<div class="code-block-wrap"><pre><code>{html.escape(code_body)}</code></pre></div>'
                )
            continue

        # Blockquote (> ...)
        if stripped.startswith(">"):
            bq_lines: list[str] = []
            while i < n and lines[i].strip().startswith(">"):
                bq_lines.append(re.sub(r"^>\s?", "", lines[i].strip()))
                i += 1
            bq_joined = "\n".join(bq_lines)
            current_text_buf.append(strip_md(bq_joined))

            # Detect inline Quick Check ("Câu hỏi:" + "Đáp án:", or question lines followed by "**Đáp án:**")
            has_answer = any("*Đáp án:*" in bl or "**Đáp án:**" in bl for bl in bq_lines)
            q_lines = [bl for bl in bq_lines if bl.strip() and "*Đáp án:*" not in bl and "**Đáp án:**" not in bl]
            a_lines = [bl for bl in bq_lines if "*Đáp án:*" in bl or "**Đáp án:**" in bl]
            if has_answer and q_lines and a_lines:
                q_html = "<br>".join(render_inline(x) for x in q_lines if x)
                a_html = "<br>".join(render_inline(x) for x in a_lines if x)
                html_parts.append(
                    '<div class="practice-card quick-check-card">'
                    '<div class="quick-check-eyebrow">Kiểm tra hiểu bài nhanh</div>'
                    f'<div class="practice-q">{q_html}</div>'
                    '<button type="button" class="practice-toggle-btn">Xem gợi ý đáp án</button>'
                    f'<div class="practice-answer">{a_html}</div>'
                    "</div>"
                )
                continue

            callout_cls = "callout"
            lower_bq = bq_joined.lower()
            if "cảnh báo" in lower_bq or "không phải là mức lỗ tối đa" in lower_bq or "flat không đồng nghĩa" in lower_bq:
                callout_cls = "callout callout-warning"
            elif "lưu ý quan trọng" in lower_bq or "mẹo học nhanh" in lower_bq:
                callout_cls = "callout callout-info"

            p_html = "".join(f"<p>{render_inline(bl)}</p>" for bl in bq_lines if bl.strip())
            html_parts.append(f'<div class="{callout_cls}">{p_html}</div>')
            continue

        # Markdown Table
        if "|" in stripped and i + 1 < n and re.match(r"^\|?[\s:|-]+\|?$", lines[i + 1].strip()):
            tbl_lines: list[str] = []
            while i < n and "|" in lines[i].strip():
                tbl_lines.append(lines[i])
                i += 1
            current_text_buf.append(strip_md(" ".join(tbl_lines)))

            table_id = None
            filter_ph = None
            status_col = None

            if chapter_id == "07-trang-thai-va-thuat-ngu":
                header_line = tbl_lines[0]
                if "Tên trạng thái trên MXPro" in header_line:
                    table_id = "statusLookupTable"
                    filter_ph = "Lọc nhanh 11 trạng thái lệnh (VD: Khớp 1 phần, Đã huỷ, Từ chối)..."
                    status_col = 0
                elif "Mức độ" in header_line and "Tên trạng thái" in header_line:
                    status_col = 1
                elif "Thuật ngữ tiếng Anh" in header_line:
                    table_id = "glossaryLookupTable"
                    filter_ph = "Lọc nhanh 22 thuật ngữ Anh – Việt (VD: Margin, Flat, P&L, Slippage)..."
            elif chapter_id == "02-so-lenh-orders" and (
                "Trạng thái trên MXPro" in tbl_lines[0] or "Trạng thái hiển thị trên MXPro" in tbl_lines[0]
            ):
                status_col = 0

            html_parts.append(
                render_table(
                    tbl_lines,
                    table_id=table_id,
                    filter_placeholder=filter_ph,
                    highlight_status_col=status_col,
                )
            )
            continue

        # Checklist (- [ ] ...)
        if re.match(r"^-\s+\[\s*[xX ]?\s*\]\s+", stripped):
            items_html: list[str] = []
            while i < n and re.match(r"^-\s+\[\s*[xX ]?\s*\]\s+", lines[i].strip()):
                item_txt = re.sub(r"^-\s+\[\s*[xX ]?\s*\]\s+", "", lines[i].strip())
                current_text_buf.append(strip_md(item_txt))
                items_html.append(
                    f'<li class="checklist-item"><input type="checkbox"><span>{render_inline(item_txt)}</span></li>'
                )
                i += 1
            html_parts.append(f'<ul class="checklist-list">{"".join(items_html)}</ul>')
            continue

        # Unordered or ordered list (with nested sub-items and indented display math)
        if re.match(r"^([-*]|\d+\.)\s+", stripped):
            is_ordered = bool(re.match(r"^\d+\.\s+", stripped))
            tag = "ol" if is_ordered else "ul"
            list_items: list[str] = []

            while i < n:
                raw_l = lines[i]
                st_l = raw_l.strip()
                if not st_l:
                    break
                # Top-level item
                if (is_ordered and re.match(r"^\d+\.\s+", raw_l)) or (
                    not is_ordered and re.match(r"^[-*]\s+", raw_l)
                ):
                    item_text = re.sub(r"^(\d+\.|[-*])\s+", "", raw_l).strip()
                    current_text_buf.append(strip_md(item_text))
                    sub_html_parts: list[str] = []
                    sub_bullets: list[str] = []
                    i += 1
                    # Consume indented continuation lines
                    while i < n and (lines[i].startswith("  ") or lines[i].startswith("\t")):
                        sub_st = lines[i].strip()
                        if not sub_st:
                            break
                        if sub_st.startswith("$$") and sub_st.endswith("$$") and len(sub_st) > 4:
                            if sub_bullets:
                                sub_html_parts.append("<ul>" + "".join(sub_bullets) + "</ul>")
                                sub_bullets = []
                            sub_html_parts.append(
                                f'<div class="math-block">{render_math_expr(sub_st[2:-2].strip())}</div>'
                            )
                        elif re.match(r"^[-*]\s+", sub_st):
                            sub_txt = re.sub(r"^[-*]\s+", "", sub_st)
                            current_text_buf.append(strip_md(sub_txt))
                            sub_bullets.append(f"<li>{render_inline(sub_txt)}</li>")
                        else:
                            current_text_buf.append(strip_md(sub_st))
                            sub_html_parts.append(f"<p>{render_inline(sub_st)}</p>")
                        i += 1
                    if sub_bullets:
                        sub_html_parts.append("<ul>" + "".join(sub_bullets) + "</ul>")
                    list_items.append(f"<li>{render_inline(item_text)}{''.join(sub_html_parts)}</li>")
                else:
                    break

            html_parts.append(f"<{tag}>{''.join(list_items)}</{tag}>")

            # Inject Chapter 01 mini interactive simulator right after Section 3.2 list
            if chapter_id == "01-kien-thuc-trading" and any(
                "Hủy lệnh" in li and "Long 4" in li for li in list_items
            ):
                html_parts.append(get_ch01_mini_stepper())
            continue

        # Regular paragraph
        para_lines: list[str] = []
        while i < n:
            st = lines[i].strip()
            if (
                not st
                or st.startswith("#")
                or st.startswith(">")
                or st.startswith("```")
                or st.startswith("$$")
                or re.match(r"^!\[([^\]]*)\]\(([^)]+)\)$", st)
                or re.fullmatch(r"-{3,}", st)
                or re.match(r"^([-*]|\d+\.)\s+", st)
                or ("|" in st and i + 1 < n and re.match(r"^\|?[\s:|-]+\|?$", lines[i + 1].strip()))
            ):
                break
            para_lines.append(st)
            i += 1
        para_text = " ".join(para_lines)
        current_text_buf.append(strip_md(para_text))
        html_parts.append(f"<p>{render_inline(para_text)}</p>")

    close_order_card_if_open()
    flush_search()
    return "\n".join(html_parts), toc_items, search_sections


def parse_chapter_06(
    h1_title: str,
    body_lines: list[str],
    make_unique_id,
) -> tuple[str, str, list[dict[str, Any]], list[dict[str, Any]]]:
    """Wrap each of the 16 scenarios into a structured Case Study card with category filter."""
    intro_lines: list[str] = []
    scenarios: list[tuple[str, list[str]]] = []
    cur_title: str | None = None
    cur_buf: list[str] = []

    for line in body_lines:
        if line.startswith("## Tình huống "):
            if cur_title is not None:
                scenarios.append((cur_title, cur_buf))
            cur_title = line[3:].strip()
            cur_buf = []
        elif cur_title is None:
            intro_lines.append(line)
        else:
            cur_buf.append(line)
    if cur_title is not None:
        scenarios.append((cur_title, cur_buf))

    intro_html, toc_items, search_sections = parse_generic_blocks(
        intro_lines, "06-tinh-huong-thuc-te", make_unique_id
    )

    filter_bar = (
        '<div class="case-filter-bar" id="caseFilterBar">'
        '<div class="case-filter-btns">'
        '<button type="button" class="quiz-filter-btn active" data-case-cat="all">Tất cả (16)</button>'
        '<button type="button" class="quiz-filter-btn" data-case-cat="open">Mở vị thế (3)</button>'
        '<button type="button" class="quiz-filter-btn" data-case-cat="modify">Sửa / Hủy lệnh (3)</button>'
        '<button type="button" class="quiz-filter-btn" data-case-cat="close">Đóng vị thế (5)</button>'
        '<button type="button" class="quiz-filter-btn" data-case-cat="risk">Rủi ro &amp; Đặc thù MXPro (5)</button>'
        "</div>"
        '<span class="table-filter-count" id="caseFilterCount">Đang hiển thị 16/16 tình huống</span>'
        "</div>"
    )

    parts = [intro_html, filter_bar]
    for title, slines in scenarios:
        # Remove trailing --- inside a scenario block
        cleaned = [l for l in slines if not re.fullmatch(r"-{3,}", l.strip())]
        m_num = re.search(r"Tình huống\s+(\d+)", title)
        num = int(m_num.group(1)) if m_num else 0
        cat_key, cat_label = CASE_CATEGORIES.get(num, ("risk", "Nghiệp vụ"))
        hid = make_unique_id(title)
        toc_items.append({"level": 2, "id": hid, "title": title})

        inner_html, _, sub_search = parse_generic_blocks(
            cleaned, "06-tinh-huong-thuc-te", make_unique_id
        )
        combined_text = " ".join(s["text"] for s in sub_search)
        search_sections.append({"heading": title, "id": hid, "text": combined_text})

        parts.append(
            f'<section class="case-study-card" data-case-category="{cat_key}">'
            f'<div class="case-study-head">'
            f'<span class="case-cat-badge">{cat_label}</span>'
            f'<h2 id="{hid}">{render_inline(title)}</h2>'
            f"</div>"
            f"{inner_html}"
            f"</section>"
        )

    return h1_title, "\n".join(parts), toc_items, search_sections


def parse_chapter_08(
    h1_title: str,
    body_lines: list[str],
    make_unique_id,
) -> tuple[str, str, list[dict[str, Any]], list[dict[str, Any]]]:
    """Render Part A normally and Part B (12 Q&As) as interactive collapsible Q&A cards."""
    split_idx = len(body_lines)
    for idx, line in enumerate(body_lines):
        if line.startswith("## Phần B"):
            split_idx = idx
            break

    part_a_lines = body_lines[:split_idx]
    part_b_lines = body_lines[split_idx:]

    html_a, toc_items, search_sections = parse_generic_blocks(
        part_a_lines, "08-seminar", make_unique_id
    )

    if not part_b_lines:
        return h1_title, html_a, toc_items, search_sections

    part_b_heading = part_b_lines[0][3:].strip()
    part_b_id = make_unique_id(part_b_heading)
    toc_items.append({"level": 2, "id": part_b_id, "title": part_b_heading})

    qa_items: list[tuple[str, str]] = []
    cur_q: str | None = None
    cur_a_lines: list[str] = []

    for line in part_b_lines[1:]:
        if line.startswith("### "):
            if cur_q is not None:
                qa_items.append((cur_q, " ".join(cur_a_lines).strip()))
            cur_q = line[4:].strip()
            cur_a_lines = []
        elif line.strip():
            cur_a_lines.append(re.sub(r"^-\s+", "", line.strip()))
    if cur_q is not None:
        qa_items.append((cur_q, " ".join(cur_a_lines).strip()))

    qa_cards: list[str] = []
    qa_search_text: list[str] = []
    for q, a in qa_items:
        qa_search_text.append(strip_md(q) + " " + strip_md(a))
        qa_cards.append(
            '<div class="practice-card">'
            f'<div class="practice-q"><strong>{render_inline(q)}</strong></div>'
            '<button type="button" class="practice-toggle-btn">Xem gợi ý đáp án</button>'
            f'<div class="practice-answer">{render_inline(a)}</div>'
            "</div>"
        )

    search_sections.append(
        {"heading": part_b_heading, "id": part_b_id, "text": " ".join(qa_search_text)}
    )

    html_b = (
        f'<h2 id="{part_b_id}">{render_inline(part_b_heading)}</h2>'
        '<div class="practice-controls">'
        '<button type="button" class="quiz-filter-btn" data-practice-toggle-all="seminarQaGroup">Mở tất cả đáp án</button>'
        "</div>"
        f'<div id="seminarQaGroup">{"".join(qa_cards)}</div>'
    )

    return h1_title, html_a + "\n" + html_b, toc_items, search_sections


def parse_chapter_09(
    h1_title: str,
    body_lines: list[str],
    make_unique_id,
) -> tuple[str, str, list[dict[str, Any]], list[dict[str, Any]]]:
    """Parse Ch 09 into Interactive 20-MCQ Quiz, 10 Essay cards, 10 Case cards, and Cheat Sheet."""
    sections: list[tuple[str, list[str]]] = []
    intro_lines: list[str] = []
    cur_h2: str | None = None
    cur_buf: list[str] = []

    for line in body_lines:
        if line.startswith("## "):
            if cur_h2 is not None:
                sections.append((cur_h2, cur_buf))
            cur_h2 = line[3:].strip()
            cur_buf = []
        elif cur_h2 is None:
            intro_lines.append(line)
        else:
            cur_buf.append(line)
    if cur_h2 is not None:
        sections.append((cur_h2, cur_buf))

    intro_html, toc_items, search_sections = parse_generic_blocks(
        intro_lines, "09-bai-tap-va-cheat-sheet", make_unique_id
    )
    parts = [intro_html]

    for sec_title, slines in sections:
        sec_id = make_unique_id(sec_title)
        toc_items.append({"level": 2, "id": sec_id, "title": sec_title})

        # Part 1: 20 MCQs
        if sec_title.startswith("Phần 1"):
            questions: list[dict[str, Any]] = []
            cur_q: dict[str, Any] | None = None
            for line in slines:
                st = line.strip()
                if st.startswith("### Câu "):
                    if cur_q:
                        questions.append(cur_q)
                    cur_q = {"title": st[4:].strip(), "options": [], "correct": "", "explanation": ""}
                elif cur_q and re.match(r"^-\s+([A-D])\.\s+(.+)$", st):
                    m = re.match(r"^-\s+([A-D])\.\s+(.+)$", st)
                    assert m is not None
                    cur_q["options"].append((m.group(1), m.group(2).strip()))
                elif cur_q and st.startswith(">") and "Đáp án:" in st:
                    ans_line = re.sub(r"^>\s?", "", st)
                    m_ans = re.search(r"\*\*Đáp án:\s*([A-D])\.?\*\*\s*(.*)", ans_line)
                    if m_ans:
                        cur_q["correct"] = m_ans.group(1)
                        cur_q["explanation"] = m_ans.group(2).strip()
            if cur_q:
                questions.append(cur_q)

            cards_html: list[str] = []
            q_search_buf: list[str] = []
            for idx, q in enumerate(questions, 1):
                q_search_buf.append(strip_md(q["title"]) + " " + strip_md(q["explanation"]))
                opts_html = "".join(
                    f'<button type="button" class="quiz-option" data-option="{letter}">'
                    f'<span class="quiz-opt-letter">{letter}</span>'
                    f"<span>{render_inline(opt_text)}</span></button>"
                    for letter, opt_text in q["options"]
                )
                cards_html.append(
                    f'<div class="quiz-card" id="cau-{idx}" data-qid="q{idx}" data-correct="{q["correct"]}">'
                    f'<div class="quiz-question-title">{render_inline(q["title"])}</div>'
                    f'<div class="quiz-options">{opts_html}</div>'
                    f'<div class="quiz-card-footer"><button type="button" class="quiz-check-single" disabled>Kiểm tra câu này</button></div>'
                    f'<div class="quiz-explanation"><strong>Đáp án đúng: {q["correct"]}.</strong><br>{render_inline(q["explanation"])}</div>'
                    f"</div>"
                )

            search_sections.append(
                {"heading": sec_title, "id": sec_id, "text": " ".join(q_search_buf)}
            )
            parts.append(
                f'<h2 id="{sec_id}">{render_inline(sec_title)}</h2>'
                '<div id="interactiveQuiz">'
                '<div class="quiz-toolbar">'
                '<div class="quiz-score-box">'
                f'<div class="quiz-score-num" id="quizScoreNum">0/{len(questions)}</div>'
                f'<div class="quiz-score-detail" id="quizScoreDetail">Đã chọn 0/{len(questions)} câu • Chưa chấm điểm</div>'
                "</div>"
                '<div class="quiz-actions">'
                '<button type="button" class="btn-primary" id="quizSubmitAll">Chấm điểm toàn bộ</button>'
                '<button type="button" class="btn-secondary" id="quizResetAll">Làm lại</button>'
                "</div>"
                "</div>"
                '<div class="quiz-filter-tabs">'
                f'<button type="button" class="quiz-filter-btn active" data-quiz-filter="all">Tất cả ({len(questions)})</button>'
                '<button type="button" class="quiz-filter-btn" data-quiz-filter="unanswered">Chưa trả lời</button>'
                '<button type="button" class="quiz-filter-btn" data-quiz-filter="wrong">Trả lời sai</button>'
                '<button type="button" class="quiz-filter-btn" data-quiz-filter="correct">Trả lời đúng</button>'
                "</div>"
                f'{"".join(cards_html)}'
                "</div>"
            )

        # Part 2 & Part 3: Essay & Practice Case cards
        elif sec_title.startswith("Phần 2") or sec_title.startswith("Phần 3"):
            group_id = "essayGroup" if sec_title.startswith("Phần 2") else "practiceCaseGroup"
            items: list[tuple[str, str]] = []
            cur_item_q: str | None = None
            cur_item_a: list[str] = []
            for line in slines:
                if re.match(r"^\d+\.\s+", line):
                    if cur_item_q is not None:
                        items.append((cur_item_q, " ".join(cur_item_a).strip()))
                    cur_item_q = line.strip()
                    cur_item_a = []
                elif cur_item_q is not None and line.strip().startswith("- "):
                    cur_item_a.append(line.strip()[2:].strip())
            if cur_item_q is not None:
                items.append((cur_item_q, " ".join(cur_item_a).strip()))

            cards = []
            buf = []
            for q_txt, a_txt in items:
                buf.append(strip_md(q_txt) + " " + strip_md(a_txt))
                cards.append(
                    '<div class="practice-card">'
                    f'<div class="practice-q">{render_inline(q_txt)}</div>'
                    '<button type="button" class="practice-toggle-btn">Xem gợi ý đáp án</button>'
                    f'<div class="practice-answer">{render_inline(a_txt)}</div>'
                    "</div>"
                )
            search_sections.append({"heading": sec_title, "id": sec_id, "text": " ".join(buf)})
            parts.append(
                f'<hr><h2 id="{sec_id}">{render_inline(sec_title)}</h2>'
                '<div class="practice-controls">'
                f'<button type="button" class="quiz-filter-btn" data-practice-toggle-all="{group_id}">Mở tất cả đáp án</button>'
                "</div>"
                f'<div id="{group_id}">{"".join(cards)}</div>'
            )

        # Part 4: Cheat Sheet 1 Page
        else:
            inner_html, sub_toc, sub_search = parse_generic_blocks(
                slines, "09-bai-tap-va-cheat-sheet", make_unique_id
            )
            toc_items.extend(sub_toc)
            search_sections.append(
                {
                    "heading": sec_title,
                    "id": sec_id,
                    "text": " ".join(s["text"] for s in sub_search),
                }
            )
            parts.append(
                f'<hr><div class="cheat-sheet-box">'
                f'<div class="cheat-sheet-head">'
                f'<h2 id="{sec_id}" style="margin:0;border:none;padding:0;">{render_inline(sec_title)}</h2>'
                f'<button type="button" class="quiz-filter-btn" onclick="window.print()">In Cheat Sheet</button>'
                f"</div>"
                f"{inner_html}"
                f"</div>"
            )

    return h1_title, "\n".join(parts), toc_items, search_sections


def extract_glossary_data(ch07_md: str) -> dict[str, Any]:
    """Parse 07_TRANG_THAI_VA_THUAT_NGU.md directly for the Quick Glossary Drawer."""
    lines = ch07_md.splitlines()
    tables: list[tuple[list[str], list[list[str]]]] = []
    i = 0
    while i < len(lines):
        st = lines[i].strip()
        if "|" in st and i + 1 < len(lines) and re.match(r"^\|?[\s:|-]+\|?$", lines[i + 1].strip()):
            tbl_lines = []
            while i < len(lines) and "|" in lines[i].strip():
                tbl_lines.append(lines[i])
                i += 1
            headers, _, rows = parse_table_rows(tbl_lines)
            tables.append((headers, rows))
        else:
            i += 1

    statuses = []
    risks = []
    tifs = []
    terms = []

    for headers, rows in tables:
        h_joined = " | ".join(headers)
        if "Tên trạng thái trên MXPro" in h_joined:
            for r in rows:
                if len(r) >= 5:
                    statuses.append(
                        {
                            "name": strip_md(r[0]),
                            "meaning": strip_md(r[1]),
                            "guide": strip_md(r[2]),
                            "next": strip_md(r[3]),
                            "confuse": strip_md(r[4]),
                        }
                    )
        elif "Mức độ" in h_joined and "Tên trạng thái" in h_joined:
            for r in rows:
                if len(r) >= 4:
                    risks.append(
                        {
                            "level": strip_md(r[0]),
                            "name": strip_md(r[1]),
                            "meaning": strip_md(r[2]),
                            "note": strip_md(r[3]),
                        }
                    )
        elif "Ký hiệu" in h_joined and "Tên tiếng Việt" in h_joined:
            for r in rows:
                if len(r) >= 3:
                    tifs.append(
                        {
                            "code": strip_md(r[0]),
                            "name": strip_md(r[1]),
                            "desc": strip_md(r[2]),
                        }
                    )
        elif "Thuật ngữ tiếng Anh" in h_joined:
            for r in rows:
                if len(r) >= 3:
                    terms.append(
                        {
                            "en": strip_md(r[0]),
                            "vi": strip_md(r[1]),
                            "desc": strip_md(r[2]),
                        }
                    )

    return {"terms": terms, "statuses": statuses, "risks": risks, "tifs": tifs}


def build_topbar(base_prefix: str) -> str:
    return f"""<header class="topbar">
  <div class="topbar-left">
    <button type="button" class="icon-btn mobile-menu-btn" id="mobileMenuBtn" aria-label="Mở menu">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 6h16M4 12h16M4 18h16"/></svg>
    </button>
    <button type="button" class="icon-btn desktop-collapse-btn" id="sidebarCollapseBtn" title="Thu gọn / Mở rộng Sidebar">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="4" width="18" height="16" rx="2"/><path d="M9 4v16"/></svg>
    </button>
    <a class="topbar-brand" href="{base_prefix}index.html">
      <span class="brand-mark">MX</span>
      <span>Giáo trình MXPro <span class="brand-sub">• Orders &amp; Positions</span></span>
    </a>
  </div>
  <div class="topbar-center">
    <button type="button" class="search-trigger" data-open-search>
      <span class="search-trigger-left">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="15" height="15"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg>
        <span>Tìm kiếm giáo trình...</span>
      </span>
      <span class="kbd-hint">⌘K</span>
    </button>
  </div>
  <div class="topbar-right">
    <button type="button" class="icon-btn" data-open-glossary title="Tra cứu nhanh thuật ngữ">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/></svg>
      <span class="btn-label-hide-sm">Thuật ngữ</span>
    </button>
    <button type="button" class="icon-btn" id="presentationToggleBtn" title="Chế độ trình chiếu Seminar (chữ lớn)">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="3" width="20" height="14" rx="2"/><path d="M8 21h8M12 17v4"/></svg>
      <span class="btn-label-hide-sm">Seminar</span>
    </button>
    <button type="button" class="icon-btn" id="themeToggleBtn" title="Chuyển chế độ Sáng / Tối">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/></svg>
    </button>
  </div>
</header>"""


def build_sidebar(
    chapters_parsed: list[dict[str, Any]], active_id: str, base_prefix: str
) -> str:
    home_cls = " active" if active_id == "home" else ""
    nav_items = [
        f'<li class="nav-item{home_cls}"><div class="nav-item-row">'
        f'<a class="nav-link" href="{base_prefix}index.html">'
        f'<span class="nav-num">★</span><span class="nav-title">Tổng quan giáo trình</span>'
        f"</a></div></li>"
    ]

    for ch in chapters_parsed:
        is_active = ch["id"] == active_id
        cls = " active expanded" if is_active else ""
        h2s = [t for t in ch["toc"] if t["level"] == 2]
        sublinks = "".join(
            f'<li><a class="nav-sublink" href="{base_prefix}chapters/{ch["id"]}.html#{t["id"]}">{html.escape(t["title"])}</a></li>'
            for t in h2s
        )
        nav_items.append(
            f'<li class="nav-item{cls}">'
            f'<div class="nav-item-row">'
            f'<a class="nav-link" href="{base_prefix}chapters/{ch["id"]}.html">'
            f'<span class="nav-status-dot" data-chapter-id="{ch["id"]}" data-status="not_started" title="Chưa học"></span>'
            f'<span class="nav-num">{ch["num"]}</span>'
            f'<span class="nav-title">{html.escape(ch["short_title"])}</span>'
            f"</a>"
            f'<button type="button" class="nav-expand-btn" aria-label="Mở rộng mục con">'
            f'<svg viewBox="0 0 20 20" fill="currentColor" width="14" height="14"><path fill-rule="evenodd" d="M7.21 14.77a.75.75 0 01.02-1.06L11.168 10 7.23 6.29a.75.75 0 111.04-1.08l4.5 4.25a.75.75 0 010 1.08l-4.5 4.25a.75.75 0 01-1.06-.02z" clip-rule="evenodd"/></svg>'
            f"</button></div>"
            f'<ul class="nav-sublist">{sublinks}</ul>'
            f"</li>"
        )

    return (
        '<aside class="sidebar" id="sidebar" aria-label="Điều hướng giáo trình">'
        '<div class="sidebar-progress-card">'
        '<div class="sidebar-progress-header"><span>Tiến độ học tập</span><span class="sidebar-progress-pct" data-progress-pct>0%</span></div>'
        '<div class="progress-bar-track"><div class="progress-bar-fill" data-progress-bar></div></div>'
        '<div class="sidebar-progress-meta" data-progress-meta>0/10 hoàn thành</div>'
        "</div>"
        '<div class="sidebar-section-label">10 Chương giáo trình</div>'
        f'<ul class="nav-list">{"".join(nav_items)}</ul>'
        '</aside><div class="sidebar-overlay" id="sidebarOverlay"></div>'
    )


def build_modals(glossary_counts: dict[str, int]) -> str:
    return f"""<!-- Search Modal -->
<div class="modal-backdrop" id="searchBackdrop" role="dialog" aria-modal="true" aria-label="Tìm kiếm giáo trình">
  <div class="search-modal">
    <div class="search-input-row">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="18" height="18" style="color:var(--text-muted);flex-shrink:0;">
        <circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>
      </svg>
      <input type="text" class="search-input" id="searchInput" placeholder="Tìm chương, thuật ngữ, trạng thái lệnh (VD: Khớp 1 phần, Flat, Ký quỹ)..." autocomplete="off">
      <button type="button" class="icon-btn" id="searchCloseBtn">Esc</button>
    </div>
    <div class="search-results" id="searchResults"></div>
    <div class="search-footer">
      <span id="searchCount">Sẵn sàng tìm kiếm</span>
      <span>↑ ↓ chọn • Enter mở • Esc đóng</span>
    </div>
  </div>
</div>

<!-- Quick Glossary Slide-over Drawer -->
<div class="glossary-backdrop" id="glossaryBackdrop" role="dialog" aria-modal="true" aria-label="Tra cứu thuật ngữ nhanh">
  <div class="glossary-drawer">
    <div class="glossary-header">
      <h3>Tra cứu Thuật ngữ &amp; Trạng thái MXPro</h3>
      <button type="button" class="icon-btn" id="glossaryCloseBtn">Đóng</button>
    </div>
    <div class="glossary-controls">
      <input type="text" class="glossary-search-input" id="glossarySearchInput" placeholder="Lọc nhanh thuật ngữ (VD: Long, Khớp 1 phần, Ký quỹ)...">
      <div class="glossary-tabs">
        <button type="button" class="glossary-tab active" data-glossary-tab="terms">Thuật ngữ ({glossary_counts["terms"]})</button>
        <button type="button" class="glossary-tab" data-glossary-tab="statuses">Trạng thái ({glossary_counts["statuses"]})</button>
        <button type="button" class="glossary-tab" data-glossary-tab="rules">Rủi ro &amp; Hiệu lực</button>
      </div>
    </div>
    <div class="glossary-body" id="glossaryBody"></div>
  </div>
</div>"""


def build_page_shell(
    *,
    title: str,
    chapter_id: str,
    base_prefix: str,
    sidebar_html: str,
    main_html: str,
    toc_html: str,
    modals_html: str,
    include_mermaid: bool = False,
) -> str:
    mermaid_script = (
        '<script src="https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.min.js"></script>\n'
        if include_mermaid
        else ""
    )
    return f"""<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(title)}</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:ital,wght@0,400;0,500;0,600;0,700;0,800;1,400&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{base_prefix}assets/css/style.css">
</head>
<body data-chapter-id="{chapter_id}" data-base-prefix="{base_prefix}">
  {build_topbar(base_prefix)}
  <div class="app-shell">
    {sidebar_html}
    <div class="main-wrapper">
      <main class="content-container">
        {main_html}
      </main>
      {toc_html}
    </div>
  </div>
  {modals_html}
  {mermaid_script}<script src="{base_prefix}assets/js/search-index.js"></script>
  <script src="{base_prefix}assets/js/glossary-data.js"></script>
  <script src="{base_prefix}assets/js/progress.js"></script>
  <script src="{base_prefix}assets/js/search.js"></script>
  <script src="{base_prefix}assets/js/quiz.js"></script>
  <script src="{base_prefix}assets/js/app.js"></script>
</body>
</html>
"""


def build_index_page(
    chapters_parsed: list[dict[str, Any]],
    modals_html: str,
) -> str:
    sidebar_html = build_sidebar(chapters_parsed, "home", "")
    chapter_cards = []
    for ch in chapters_parsed:
        h2_count = len([t for t in ch["toc"] if t["level"] == 2])
        chapter_cards.append(
            f'<a class="chapter-card" href="chapters/{ch["id"]}.html">'
            f'<div class="chapter-card-top">'
            f'<span class="chapter-card-num">CHƯƠNG {ch["num"]}</span>'
            f'<span class="chapter-card-status" data-chapter-id="{ch["id"]}" data-status="not_started">Chưa học</span>'
            f"</div>"
            f'<h3 class="chapter-card-title">{html.escape(ch["short_title"])}</h3>'
            f'<p class="chapter-card-desc">{html.escape(ch["desc"])}</p>'
            f'<div class="chapter-card-meta"><span>{h2_count} mục chính</span><span>{html.escape(ch["time"])}</span></div>'
            f"</a>"
        )

    main_html = f"""
<section class="hero-section">
  <div class="hero-eyebrow">Giáo trình tự học &amp; Đào tạo nghiệp vụ MXPro</div>
  <h1 class="hero-title">Giáo trình Trading – Orders &amp; Positions trên MXPro</h1>
  <p class="hero-subtitle">
    Dành cho người mới bắt đầu từ con số 0: hiểu rõ bản chất <strong>Giao dịch phái sinh</strong>, <strong>Sổ lệnh (Orders)</strong>, <strong>Quản lý vị thế (Positions)</strong> và cách ứng dụng <strong>MXPro</strong> vận hành thực tế — không cần nền tảng tài chính hay kỹ thuật trước đó.
  </p>
  <div class="hero-actions">
    <a class="btn-primary" href="chapters/00-tong-quan.html">Bắt đầu học từ Chương 00 →</a>
    <a class="btn-secondary" href="chapters/09-bai-tap-va-cheat-sheet.html">Làm trắc nghiệm (20 câu)</a>
    <button type="button" class="btn-secondary" data-open-glossary>Tra cứu thuật ngữ</button>
  </div>
</section>

<div class="overview-progress-bar">
  <div class="overview-progress-left">
    <div class="overview-progress-top">
      <span>Tiến độ hoàn thành giáo trình</span>
      <span data-progress-pct>0%</span>
    </div>
    <div class="progress-bar-track"><div class="progress-bar-fill" data-progress-bar></div></div>
    <div class="sidebar-progress-meta" style="margin-top:6px;" data-progress-meta>0/10 hoàn thành</div>
  </div>
  <button type="button" class="quiz-filter-btn" id="resetProgressBtn">Đặt lại tiến độ</button>
</div>

<section class="next-step-banner" id="nextChapterBanner">
  <div>
    <div class="next-step-eyebrow" data-next-label>Gợi ý bắt đầu</div>
    <h2 class="next-step-title" data-next-title>Chương 00: Tổng quan giáo trình (10 phút)</h2>
    <p class="next-step-desc" data-next-desc>Bức tranh toàn cảnh 6 bước giao dịch và 4 chân lý cốt lõi.</p>
  </div>
  <a class="btn-primary" href="chapters/00-tong-quan.html" data-next-link>Học chương này →</a>
</section>

<div class="callout callout-info">
  <p><strong>Lưu ý quan trọng:</strong> Đây là giáo trình tự học và đào tạo nghiệp vụ về <strong>Sổ lệnh (Orders)</strong> và <strong>Quản lý vị thế (Positions)</strong> trên ứng dụng MXPro. Tài liệu chỉ phục vụ mục đích học tập, <strong>không phải</strong> khuyến nghị mua/bán hay hướng dẫn đặt lệnh trên tài khoản thật.</p>
  <p><strong>Chuẩn giao diện thực tế:</strong> Chương 02, 03 và 04 tích hợp ảnh chụp thật của ứng dụng MXPro lúc <strong>21:35 ngày 08/12/2026</strong>, tiểu khoản <strong>ACM</strong>, mã <strong>PL1NYF27</strong> (hỗ trợ bấm phóng to và bật/tắt chú thích số trên ảnh).</p>
</div>

<h2 style="font-size:1.22rem;color:var(--text-primary);margin:26px 0 8px;">Mục tiêu sau khi hoàn thành 10 chương</h2>
<div class="goals-grid">
  <div class="goal-item"><span class="goal-num">1</span><span><strong>Hiểu tận gốc bản chất nghiệp vụ</strong> bằng ngôn ngữ đời thường: Long, Short, Flat, Khớp một phần, Giá bình quân, Ký quỹ, Lãi/Lỗ.</span></div>
  <div class="goal-item"><span class="goal-num">2</span><span><strong>Đọc hiểu mọi thông tin trên màn hình MXPro:</strong> biết lệnh đang ở trạng thái nào, vị thế lãi/lỗ ra sao và còn rủi ro tiềm ẩn nào không.</span></div>
  <div class="goal-item"><span class="goal-num">3</span><span><strong>Tránh các sai lầm đắt giá của người mới:</strong> không nhầm hủy lệnh với đóng vị thế, không nhầm trạng thái Flat với việc đã hết lệnh chờ.</span></div>
  <div class="goal-item"><span class="goal-num">4</span><span><strong>Tự tin trình bày Seminar 45–60 phút</strong> và trả lời mạch lạc các tình huống nghiệp vụ thực tế từ người nghe.</span></div>
</div>

<h2 style="font-size:1.22rem;color:var(--text-primary);margin:26px 0 8px;">Lộ trình dòng chảy nghiệp vụ giao dịch</h2>
{render_flow_explorer_widget()}

<h2 style="font-size:1.22rem;color:var(--text-primary);margin:26px 0 8px;">Cách phân biệt 3 loại thông tin trong giáo trình</h2>
<div class="legend-grid">
  <div class="legend-card">
    <span class="info-badge info-badge-a">Kiến thức nền</span>
    <p>Nguyên lý phổ biến trong giao dịch hàng hóa phái sinh, áp dụng chung cho người mới bắt đầu.</p>
  </div>
  <div class="legend-card">
    <span class="info-badge info-badge-b">MXPro thực tế</span>
    <p>Những màn hình, loại lệnh, trạng thái và quy tắc đã được kiểm chứng là có thật trên ứng dụng MXPro.</p>
  </div>
  <div class="legend-card">
    <span class="info-badge info-badge-c">Chưa xác minh</span>
    <p>Quy tắc xử lý nằm phía hệ thống máy chủ / sở giao dịch mà chưa có đủ căn cứ kết luận từ ứng dụng.</p>
  </div>
</div>

<h2 style="font-size:1.25rem;color:var(--text-primary);margin:28px 0 12px;">Danh sách 10 chương giáo trình</h2>
<div class="chapter-grid">
  {"".join(chapter_cards)}
</div>
"""

    return build_page_shell(
        title="Tổng quan — Giáo trình Trading Orders & Positions MXPro",
        chapter_id="home",
        base_prefix="",
        sidebar_html=sidebar_html,
        main_html=main_html,
        toc_html="",
        modals_html=modals_html,
        include_mermaid=False,
    )


def build_chapter_page(
    ch: dict[str, Any],
    idx: int,
    chapters_parsed: list[dict[str, Any]],
    modals_html: str,
) -> str:
    sidebar_html = build_sidebar(chapters_parsed, ch["id"], "../")

    # Right Table of Contents
    toc_links = "".join(
        f'<li><a class="toc-link{" toc-h3" if t["level"] == 3 else ""}" href="#{t["id"]}">{html.escape(t["title"])}</a></li>'
        for t in ch["toc"]
    )
    toc_html = (
        '<aside class="toc-aside" aria-label="Mục lục bài học">'
        '<div class="toc-title">Trong bài này</div>'
        f'<ul class="toc-list">{toc_links}</ul>'
        "</aside>"
        if toc_links
        else ""
    )

    # Prev / Next navigation
    if idx > 0:
        prev_ch = chapters_parsed[idx - 1]
        prev_card = (
            f'<a class="chapter-nav-card" href="{prev_ch["id"]}.html">'
            f'<span class="chapter-nav-label">← Bài trước</span>'
            f'<span class="chapter-nav-title">Chương {prev_ch["num"]}: {html.escape(prev_ch["short_title"])}</span>'
            f"</a>"
        )
    else:
        prev_card = (
            '<a class="chapter-nav-card" href="../index.html">'
            '<span class="chapter-nav-label">← Quay lại</span>'
            '<span class="chapter-nav-title">Tổng quan giáo trình</span>'
            "</a>"
        )

    if idx < len(chapters_parsed) - 1:
        next_ch = chapters_parsed[idx + 1]
        next_card = (
            f'<a class="chapter-nav-card next" href="{next_ch["id"]}.html">'
            f'<span class="chapter-nav-label">Bài tiếp theo →</span>'
            f'<span class="chapter-nav-title">Chương {next_ch["num"]}: {html.escape(next_ch["short_title"])}</span>'
            f"</a>"
        )
    else:
        next_card = (
            '<a class="chapter-nav-card next" href="../index.html">'
            '<span class="chapter-nav-label">Hoàn thành →</span>'
            '<span class="chapter-nav-title">Quay lại Tổng quan giáo trình</span>'
            "</a>"
        )

    main_html = f"""
<nav class="breadcrumb" aria-label="Breadcrumb">
  <a href="../index.html">Giáo trình MXPro</a>
  <span>/</span>
  <span>Chương {ch["num"]}: {html.escape(ch["short_title"])}</span>
</nav>
<header class="chapter-header">
  <div class="chapter-meta-row">
    <span class="chapter-pill">CHƯƠNG {ch["num"]}</span>
    <span class="reading-time">Thời lượng gợi ý: {html.escape(ch["time"])}</span>
  </div>
  <h1 class="chapter-title">{html.escape(ch["h1_title"])}</h1>
  <p class="chapter-desc">{html.escape(ch["desc"])}</p>
  <div class="progress-control-bar">
    <span class="progress-control-label">Trạng thái học chương này:</span>
    <div class="progress-btn-group">
      <button type="button" class="progress-status-btn" data-set-status="not_started">Chưa học</button>
      <button type="button" class="progress-status-btn" data-set-status="in_progress">Đang học</button>
      <button type="button" class="progress-status-btn" data-set-status="completed">Đã hoàn thành</button>
    </div>
  </div>
</header>
<article class="prose">
{ch["body_html"]}
</article>
<nav class="chapter-footer-nav" aria-label="Điều hướng chương">
  {prev_card}
  {next_card}
</nav>
"""

    include_mermaid = 'class="mermaid"' in ch["body_html"]
    return build_page_shell(
        title=f'Chương {ch["num"]}: {ch["short_title"]} — Giáo trình MXPro',
        chapter_id=ch["id"],
        base_prefix="../",
        sidebar_html=sidebar_html,
        main_html=main_html,
        toc_html=toc_html,
        modals_html=modals_html,
        include_mermaid=include_mermaid,
    )


def main() -> None:
    if not MD_DIR.exists():
        raise SystemExit(f"Markdown source folder not found: {MD_DIR}")

    CHAPTERS_OUT_DIR.mkdir(parents=True, exist_ok=True)
    JS_OUT_DIR.mkdir(parents=True, exist_ok=True)
    IMG_OUT_DIR.mkdir(parents=True, exist_ok=True)

    # Sync real MXPro UI screenshots into assets/images/ for GitHub Pages deployment
    copied_images = 0
    if IMG_SRC_DIR.exists():
        for img_file in sorted(IMG_SRC_DIR.iterdir()):
            if img_file.is_file() and img_file.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}:
                shutil.copy2(img_file, IMG_OUT_DIR / img_file.name)
                copied_images += 1

    # Remove stale old chapter file if present
    old_ch05 = CHAPTERS_OUT_DIR / "05-mxpro-implementation.html"
    if old_ch05.exists():
        old_ch05.unlink()

    chapters_parsed: list[dict[str, Any]] = []
    search_index: list[dict[str, Any]] = []
    glossary_data: dict[str, Any] = {"terms": [], "statuses": [], "risks": [], "tifs": []}

    for meta in CHAPTERS:
        md_path = MD_DIR / meta["file"]
        md_text = md_path.read_text(encoding="utf-8")

        if meta["id"] == "07-trang-thai-va-thuat-ngu":
            glossary_data = extract_glossary_data(md_text)

        h1_title, body_html, toc_items, sections = parse_markdown_body(md_text, meta["id"])
        entry = dict(meta)
        entry["h1_title"] = h1_title
        entry["body_html"] = body_html
        entry["toc"] = toc_items
        chapters_parsed.append(entry)

        for sec in sections:
            url = f'chapters/{meta["id"]}.html' + (f'#{sec["id"]}' if sec["id"] else "")
            search_index.append(
                {
                    "chapterId": meta["id"],
                    "chapterNum": meta["num"],
                    "chapterTitle": meta["short_title"],
                    "heading": sec["heading"],
                    "url": url,
                    "text": sec["text"],
                }
            )

    glossary_counts = {
        "terms": len(glossary_data["terms"]),
        "statuses": len(glossary_data["statuses"]),
    }
    modals_html = build_modals(glossary_counts)

    # Write JS data files
    (JS_OUT_DIR / "glossary-data.js").write_text(
        "window.MXPRO_GLOSSARY = " + json.dumps(glossary_data, ensure_ascii=False, indent=2) + ";\n",
        encoding="utf-8",
    )
    (JS_OUT_DIR / "search-index.js").write_text(
        "window.MXPRO_SEARCH_INDEX = " + json.dumps(search_index, ensure_ascii=False) + ";\n",
        encoding="utf-8",
    )

    # Write index.html
    (OUT_DIR / "index.html").write_text(
        build_index_page(chapters_parsed, modals_html),
        encoding="utf-8",
    )

    # Write all 10 chapter pages
    for idx, ch in enumerate(chapters_parsed):
        out_path = CHAPTERS_OUT_DIR / f'{ch["id"]}.html'
        out_path.write_text(
            build_chapter_page(ch, idx, chapters_parsed, modals_html),
            encoding="utf-8",
        )

    print(f"Built index.html + {len(chapters_parsed)} chapters in {OUT_DIR} ({copied_images} images synced)")
    print(
        f"Indexed {len(search_index)} sections; Glossary: {glossary_counts['terms']} terms, "
        f"{glossary_counts['statuses']} statuses, {len(glossary_data['risks'])} risks, {len(glossary_data['tifs'])} TIFs."
    )


if __name__ == "__main__":
    main()
