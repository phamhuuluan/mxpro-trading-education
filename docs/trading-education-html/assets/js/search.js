/* ==========================================================================
   MXPro Trading Academy — Instant Full-Text Search (Offline-Ready)
   ========================================================================== */
(function () {
  function normalizeVi(str) {
    return (str || '')
      .toLowerCase()
      .normalize('NFD')
      .replace(/[\u0300-\u036f]/g, '')
      .replace(/đ/g, 'd')
      .replace(/Đ/g, 'd');
  }

  function escapeHtml(str) {
    return (str || '')
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;');
  }

  function buildSnippet(text, queryTokens) {
    if (!text) return '';
    const normText = normalizeVi(text);
    let firstIdx = -1;
    for (let i = 0; i < queryTokens.length; i++) {
      const idx = normText.indexOf(queryTokens[i]);
      if (idx !== -1 && (firstIdx === -1 || idx < firstIdx)) {
        firstIdx = idx;
      }
    }
    const start = firstIdx > 45 ? firstIdx - 45 : 0;
    const end = Math.min(text.length, start + 180);
    let slice = text.slice(start, end).trim();
    if (start > 0) slice = '…' + slice;
    if (end < text.length) slice = slice + '…';

    let escaped = escapeHtml(slice);
    // Highlight matching tokens (case-insensitive)
    queryTokens.forEach(function (tok) {
      if (tok.length < 2) return;
      const safeTok = tok.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
      try {
        const re = new RegExp('(' + safeTok + ')', 'gi');
        escaped = escaped.replace(re, '<mark>$1</mark>');
      } catch (e) {}
    });
    return escaped;
  }

  function initSearch() {
    const backdrop = document.getElementById('searchBackdrop');
    const input = document.getElementById('searchInput');
    const resultsEl = document.getElementById('searchResults');
    const countEl = document.getElementById('searchCount');
    const triggers = document.querySelectorAll('[data-open-search]');
    const closeBtn = document.getElementById('searchCloseBtn');
    const basePrefix = document.body.getAttribute('data-base-prefix') || '';

    if (!backdrop || !input || !resultsEl) return;

    const index = window.MXPRO_SEARCH_INDEX || [];
    let selectedIdx = 0;
    let currentMatches = [];

    function openModal() {
      backdrop.classList.add('open');
      input.focus();
      input.select();
      if (!input.value.trim()) {
        renderQuickSuggestions();
      }
    }

    function closeModal() {
      backdrop.classList.remove('open');
    }

    function renderQuickSuggestions() {
      const suggestions = ['Khớp 1 phần', 'Khối lượng khả dụng', 'Giá bình quân', 'STOP-LIMIT', 'Đóng một phần', 'Flat', 'Ký quỹ', 'TP/SL'];
      resultsEl.innerHTML =
        '<div class="search-empty">' +
        '<p style="margin:0 0 12px;">Nhập từ khóa để tìm trong toàn bộ 10 chương (hỗ trợ gõ không dấu).</p>' +
        '<div style="display:flex;flex-wrap:wrap;gap:6px;justify-content:center;">' +
        suggestions
          .map(function (s) {
            return '<button type="button" class="quiz-filter-btn" data-suggest="' + escapeHtml(s) + '">' + escapeHtml(s) + '</button>';
          })
          .join('') +
        '</div></div>';
      if (countEl) countEl.textContent = index.length + ' mục đã lập chỉ mục';

      resultsEl.querySelectorAll('[data-suggest]').forEach(function (btn) {
        btn.addEventListener('click', function () {
          input.value = btn.getAttribute('data-suggest');
          runSearch(input.value);
          input.focus();
        });
      });
    }

    function runSearch(rawQuery) {
      const q = rawQuery.trim();
      if (!q) {
        currentMatches = [];
        renderQuickSuggestions();
        return;
      }

      const normQ = normalizeVi(q);
      const tokens = normQ.split(/\s+/).filter(Boolean);

      const scored = [];
      for (let i = 0; i < index.length; i++) {
        const item = index[i];
        const normTitle = normalizeVi(item.chapterTitle);
        const normHeading = normalizeVi(item.heading);
        const normBody = normalizeVi(item.text);

        let allMatch = true;
        let score = 0;
        for (let t = 0; t < tokens.length; t++) {
          const tok = tokens[t];
          const inHeading = normHeading.indexOf(tok) !== -1;
          const inTitle = normTitle.indexOf(tok) !== -1;
          const inBody = normBody.indexOf(tok) !== -1;
          if (!inHeading && !inTitle && !inBody) {
            allMatch = false;
            break;
          }
          if (inHeading) score += 12;
          if (inTitle) score += 8;
          if (inBody) score += 3;
        }

        if (allMatch) {
          if (normHeading.indexOf(normQ) !== -1) score += 15;
          if (normBody.indexOf(normQ) !== -1) score += 6;
          scored.push({ item: item, score: score });
        }
      }

      scored.sort(function (a, b) {
        return b.score - a.score;
      });

      currentMatches = scored.slice(0, 24);
      selectedIdx = 0;

      if (countEl) {
        countEl.textContent = scored.length + ' kết quả' + (scored.length > 24 ? ' (hiển thị 24)' : '');
      }

      if (currentMatches.length === 0) {
        resultsEl.innerHTML = '<div class="search-empty">Không tìm thấy nội dung phù hợp với "<strong>' + escapeHtml(q) + '</strong>".</div>';
        return;
      }

      resultsEl.innerHTML = currentMatches
        .map(function (m, idx) {
          const it = m.item;
          const href = basePrefix + it.url + (it.anchor ? '#' + it.anchor : '');
          const snippet = buildSnippet(it.text, tokens);
          return (
            '<a class="search-result-item' + (idx === 0 ? ' selected' : '') + '" href="' + href + '" data-idx="' + idx + '">' +
            '<div class="search-result-chapter">' + escapeHtml(it.chapterNum + ' • ' + it.chapterTitle) + '</div>' +
            '<div class="search-result-heading">' + escapeHtml(it.heading) + '</div>' +
            '<div class="search-result-snippet">' + snippet + '</div>' +
            '</a>'
          );
        })
        .join('');

      resultsEl.querySelectorAll('.search-result-item').forEach(function (el) {
        el.addEventListener('click', function () {
          closeModal();
        });
      });
    }

    function updateSelection(newIdx) {
      const items = resultsEl.querySelectorAll('.search-result-item');
      if (!items.length) return;
      selectedIdx = (newIdx + items.length) % items.length;
      items.forEach(function (el, i) {
        el.classList.toggle('selected', i === selectedIdx);
      });
      items[selectedIdx].scrollIntoView({ block: 'nearest' });
    }

    triggers.forEach(function (t) {
      t.addEventListener('click', openModal);
    });
    if (closeBtn) closeBtn.addEventListener('click', closeModal);
    backdrop.addEventListener('click', function (e) {
      if (e.target === backdrop) closeModal();
    });

    input.addEventListener('input', function () {
      runSearch(input.value);
    });

    input.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowDown') {
        e.preventDefault();
        updateSelection(selectedIdx + 1);
      } else if (e.key === 'ArrowUp') {
        e.preventDefault();
        updateSelection(selectedIdx - 1);
      } else if (e.key === 'Enter') {
        const active = resultsEl.querySelector('.search-result-item.selected');
        if (active) {
          e.preventDefault();
          closeModal();
          window.location.href = active.getAttribute('href');
        }
      } else if (e.key === 'Escape') {
        closeModal();
      }
    });

    document.addEventListener('keydown', function (e) {
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') {
        e.preventDefault();
        if (backdrop.classList.contains('open')) closeModal();
        else openModal();
      } else if (e.key === 'Escape' && backdrop.classList.contains('open')) {
        closeModal();
      }
    });
  }

  window.MXProSearch = {
    normalizeVi: normalizeVi,
    init: initSearch
  };
})();
