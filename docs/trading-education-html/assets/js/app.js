/* ==========================================================================
   MXPro Trading Academy — Main App Controller
   Sidebar, TOC Scroll-Spy, Code Copy, Mermaid, Quick Glossary, Theme & Seminar
   ========================================================================== */
(function () {
  const THEME_KEY = 'mxpro_edu_theme';
  const SIDEBAR_KEY = 'mxpro_edu_sidebar_collapsed';

  function getSaved(key) {
    try {
      return localStorage.getItem(key);
    } catch (e) {
      return null;
    }
  }

  function setSaved(key, val) {
    try {
      localStorage.setItem(key, val);
    } catch (e) {}
  }

  /* ---------- Theme Toggle ---------- */
  function initTheme() {
    const saved = getSaved(THEME_KEY);
    if (saved === 'dark') {
      document.documentElement.setAttribute('data-theme', 'dark');
    }
    const btn = document.getElementById('themeToggleBtn');
    if (!btn) return;
    function syncLabel() {
      const isDark = document.documentElement.getAttribute('data-theme') === 'dark';
      btn.setAttribute('title', isDark ? 'Chuyển sang giao diện Sáng' : 'Chuyển sang giao diện Tối');
      btn.classList.toggle('active', isDark);
    }
    syncLabel();
    btn.addEventListener('click', function () {
      const isDark = document.documentElement.getAttribute('data-theme') === 'dark';
      if (isDark) {
        document.documentElement.removeAttribute('data-theme');
        setSaved(THEME_KEY, 'light');
      } else {
        document.documentElement.setAttribute('data-theme', 'dark');
        setSaved(THEME_KEY, 'dark');
      }
      syncLabel();
      reRenderMermaid();
    });
  }

  /* ---------- Seminar Presentation Mode ---------- */
  function initPresentationMode() {
    const btn = document.getElementById('presentationToggleBtn');
    if (!btn) return;
    btn.addEventListener('click', function () {
      const active = document.documentElement.getAttribute('data-presentation') === 'true';
      if (active) {
        document.documentElement.removeAttribute('data-presentation');
        document.body.removeAttribute('data-presentation');
        btn.classList.remove('active');
      } else {
        document.documentElement.setAttribute('data-presentation', 'true');
        document.body.setAttribute('data-presentation', 'true');
        btn.classList.add('active');
      }
    });
  }

  /* ---------- Sidebar Collapse, Expandable Sub-items & Mobile Drawer ---------- */
  function initSidebar() {
    const collapseBtn = document.getElementById('sidebarCollapseBtn');
    const mobileBtn = document.getElementById('mobileMenuBtn');
    const overlay = document.getElementById('sidebarOverlay');

    if (getSaved(SIDEBAR_KEY) === 'true' && window.innerWidth > 960) {
      document.body.classList.add('sidebar-collapsed');
    }

    if (collapseBtn) {
      collapseBtn.addEventListener('click', function () {
        const collapsed = document.body.classList.toggle('sidebar-collapsed');
        setSaved(SIDEBAR_KEY, collapsed ? 'true' : 'false');
      });
    }

    function closeMobileSidebar() {
      document.body.classList.remove('mobile-sidebar-open');
    }

    if (mobileBtn) {
      mobileBtn.addEventListener('click', function () {
        document.body.classList.toggle('mobile-sidebar-open');
      });
    }

    if (overlay) {
      overlay.addEventListener('click', closeMobileSidebar);
    }

    // Expandable sub-sections in sidebar
    document.querySelectorAll('.nav-expand-btn').forEach(function (btn) {
      btn.addEventListener('click', function (e) {
        e.preventDefault();
        e.stopPropagation();
        const item = btn.closest('.nav-item');
        if (item) item.classList.toggle('expanded');
      });
    });

    // Close mobile sidebar when clicking a sublink
    document.querySelectorAll('.sidebar a').forEach(function (a) {
      a.addEventListener('click', closeMobileSidebar);
    });
  }

  /* ---------- Right Table of Contents Scroll-Spy ---------- */
  function initTocScrollSpy() {
    const tocLinks = Array.from(document.querySelectorAll('.toc-link'));
    if (!tocLinks.length) return;

    const targets = tocLinks
      .map(function (link) {
        const id = (link.getAttribute('href') || '').replace(/^#/, '');
        const el = document.getElementById(id);
        return el ? { id: id, el: el, link: link } : null;
      })
      .filter(Boolean);

    if (!targets.length) return;

    function setActive(id) {
      tocLinks.forEach(function (l) {
        l.classList.toggle('active', l.getAttribute('href') === '#' + id);
      });
    }

    if ('IntersectionObserver' in window) {
      const observer = new IntersectionObserver(
        function (entries) {
          entries.forEach(function (entry) {
            if (entry.isIntersecting) {
              setActive(entry.target.id);
            }
          });
        },
        { rootMargin: '-80px 0px -70% 0px', threshold: 0 }
      );
      targets.forEach(function (t) {
        observer.observe(t.el);
      });
    }

    // Fallback on scroll for top/bottom of page
    window.addEventListener(
      'scroll',
      function () {
        const scrollPos = window.scrollY + 110;
        let current = targets[0].id;
        for (let i = 0; i < targets.length; i++) {
          if (targets[i].el.offsetTop <= scrollPos) {
            current = targets[i].id;
          }
        }
        setActive(current);
      },
      { passive: true }
    );
  }

  /* ---------- Code Block Copy Buttons ---------- */
  function initCodeCopy() {
    document.querySelectorAll('.copy-btn').forEach(function (btn) {
      btn.addEventListener('click', function () {
        const wrap = btn.closest('.code-block-wrap, .mermaid-card');
        if (!wrap) return;
        const codeEl = wrap.querySelector('pre code, .mermaid-source');
        if (!codeEl) return;
        const text = codeEl.textContent || '';
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(text).then(function () {
            showCopied(btn);
          });
        } else {
          const ta = document.createElement('textarea');
          ta.value = text;
          document.body.appendChild(ta);
          ta.select();
          try {
            document.execCommand('copy');
            showCopied(btn);
          } catch (e) {}
          document.body.removeChild(ta);
        }
      });
    });
  }

  function showCopied(btn) {
    const orig = btn.textContent;
    btn.textContent = 'Đã sao chép';
    btn.classList.add('copied');
    setTimeout(function () {
      btn.textContent = orig;
      btn.classList.remove('copied');
    }, 1800);
  }

  /* ---------- Mermaid Diagrams & Lightbox ---------- */
  function renderMermaidDiagrams() {
    const cards = document.querySelectorAll('.mermaid-card');
    if (!cards.length) return;

    // Store raw source for theme re-rendering
    cards.forEach(function (card) {
      const mEl = card.querySelector('.mermaid');
      if (mEl && !mEl.getAttribute('data-source')) {
        mEl.setAttribute('data-source', mEl.textContent.trim());
      }
    });

    if (window.mermaid) {
      const isDark = document.documentElement.getAttribute('data-theme') === 'dark';
      window.mermaid.initialize({
        startOnLoad: false,
        theme: isDark ? 'dark' : 'neutral',
        securityLevel: 'loose',
        fontFamily: 'Be Vietnam Pro, -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, sans-serif',
        flowchart: { htmlLabels: true, curve: 'basis' },
        sequence: { useMaxWidth: true, wrap: true }
      });
      try {
        window.mermaid.run({ querySelector: '.mermaid' });
      } catch (e) {}
    }

    // Bind toolbar buttons once
    cards.forEach(function (card) {
      if (card.getAttribute('data-bound')) return;
      card.setAttribute('data-bound', 'true');

      const toggleSrcBtn = card.querySelector('[data-mermaid-source-toggle]');
      const srcEl = card.querySelector('.mermaid-source');
      if (toggleSrcBtn && srcEl) {
        toggleSrcBtn.addEventListener('click', function () {
          const open = srcEl.classList.toggle('open');
          toggleSrcBtn.textContent = open ? 'Ẩn mã nguồn' : 'Mã Mermaid';
        });
      }

      const zoomBtn = card.querySelector('[data-mermaid-zoom]');
      if (zoomBtn) {
        zoomBtn.addEventListener('click', function () {
          const svg = card.querySelector('.mermaid svg');
          if (!svg) return;
          openLightbox(card.getAttribute('data-diagram-title') || 'Sơ đồ nghiệp vụ', svg.outerHTML);
        });
      }
    });
  }

  function reRenderMermaid() {
    if (!window.mermaid) return;
    document.querySelectorAll('.mermaid-card .mermaid').forEach(function (el) {
      const src = el.getAttribute('data-source');
      if (src) {
        el.removeAttribute('data-processed');
        el.textContent = src;
      }
    });
    renderMermaidDiagrams();
  }

  function ensureLightboxModal() {
    let modal = document.getElementById('diagramLightbox');
    if (!modal) {
      modal = document.createElement('div');
      modal.id = 'diagramLightbox';
      modal.className = 'lightbox-modal';
      modal.setAttribute('role', 'dialog');
      modal.setAttribute('aria-modal', 'true');
      modal.innerHTML =
        '<div class="lightbox-inner">' +
        '<div class="lightbox-header">' +
        '<span id="lightboxTitle"></span>' +
        '<div class="lightbox-controls">' +
        '<button type="button" class="ui-figure-btn" id="lightboxZoomOut" title="Thu nhỏ" style="display:none;">−</button>' +
        '<span class="lightbox-zoom-pct" id="lightboxZoomPct" style="display:none;">Vừa khung</span>' +
        '<button type="button" class="ui-figure-btn" id="lightboxZoomIn" title="Phóng to" style="display:none;">+</button>' +
        '<button type="button" class="ui-figure-btn" id="lightboxZoomReset" title="Đặt lại" style="display:none;">Vừa khung</button>' +
        '<button type="button" class="icon-btn" id="lightboxCloseBtn">Đóng (Esc)</button>' +
        '</div></div>' +
        '<div class="lightbox-body" id="lightboxBody"></div>' +
        '</div>';
      document.body.appendChild(modal);
      modal.addEventListener('click', function (e) {
        if (e.target === modal) modal.classList.remove('open');
      });
      modal.querySelector('#lightboxCloseBtn').addEventListener('click', function () {
        modal.classList.remove('open');
      });
      document.addEventListener('keydown', function (e) {
        if (!modal.classList.contains('open')) return;
        if (e.key === 'Escape') {
          modal.classList.remove('open');
        } else if (modal.getAttribute('data-mode') === 'image') {
          if (e.key === '+' || e.key === '=') {
            const btn = modal.querySelector('#lightboxZoomIn');
            if (btn) btn.click();
          } else if (e.key === '-') {
            const btn = modal.querySelector('#lightboxZoomOut');
            if (btn) btn.click();
          } else if (e.key === '0') {
            const btn = modal.querySelector('#lightboxZoomReset');
            if (btn) btn.click();
          }
        }
      });
    }
    return modal;
  }

  function openLightbox(title, svgHtml) {
    const modal = ensureLightboxModal();
    modal.setAttribute('data-mode', 'svg');
    ['#lightboxZoomOut', '#lightboxZoomPct', '#lightboxZoomIn', '#lightboxZoomReset'].forEach(function (sel) {
      const el = modal.querySelector(sel);
      if (el) el.style.display = 'none';
    });
    const body = modal.querySelector('#lightboxBody');
    body.classList.remove('is-image-mode');
    modal.querySelector('#lightboxTitle').textContent = title;
    body.innerHTML = svgHtml;
    modal.classList.add('open');
  }

  function openImageLightbox(src, title) {
    const modal = ensureLightboxModal();
    modal.setAttribute('data-mode', 'image');
    const zoomOutBtn = modal.querySelector('#lightboxZoomOut');
    const zoomInBtn = modal.querySelector('#lightboxZoomIn');
    const zoomResetBtn = modal.querySelector('#lightboxZoomReset');
    const zoomPctEl = modal.querySelector('#lightboxZoomPct');
    [zoomOutBtn, zoomInBtn, zoomResetBtn, zoomPctEl].forEach(function (el) {
      if (el) el.style.display = '';
    });

    const body = modal.querySelector('#lightboxBody');
    body.classList.add('is-image-mode');
    modal.querySelector('#lightboxTitle').textContent = title || 'Ảnh giao diện MXPro';
    body.innerHTML = '<div class="lightbox-img-wrap"><img class="lightbox-img" alt=""></div>';
    const img = body.querySelector('.lightbox-img');
    img.src = src;
    img.alt = title || 'Ảnh giao diện MXPro';

    let scale = 0; // 0 = fit-to-screen, >0 = explicit zoom percentage relative to naturalWidth
    function applyZoom() {
      if (scale === 0) {
        img.classList.remove('is-zoomed');
        img.style.width = '';
        if (zoomPctEl) zoomPctEl.textContent = 'Vừa khung';
      } else {
        img.classList.add('is-zoomed');
        const baseW = img.naturalWidth || 480;
        img.style.width = Math.round(baseW * scale) + 'px';
        if (zoomPctEl) zoomPctEl.textContent = Math.round(scale * 100) + '%';
      }
    }

    zoomInBtn.onclick = function () {
      scale = scale === 0 ? 1.25 : Math.min(3, +(scale + 0.25).toFixed(2));
      applyZoom();
    };
    zoomOutBtn.onclick = function () {
      if (scale === 0) {
        scale = 0.75;
      } else if (scale <= 0.75) {
        scale = 0;
      } else {
        scale = +(scale - 0.25).toFixed(2);
      }
      applyZoom();
    };
    zoomResetBtn.onclick = function () {
      scale = 0;
      applyZoom();
    };
    img.onclick = function () {
      scale = scale === 0 ? 1.5 : 0;
      applyZoom();
    };

    applyZoom();
    modal.classList.add('open');
  }

  /* ---------- Real MXPro UI Screenshots: Zoom & Pin Toggle ---------- */
  function initImageFigures() {
    document.querySelectorAll('[data-img-zoom]').forEach(function (el) {
      el.addEventListener('click', function () {
        const src = el.getAttribute('data-img-src') || el.getAttribute('src');
        const title = el.getAttribute('data-img-title') || el.getAttribute('alt') || 'Ảnh giao diện MXPro';
        if (src) openImageLightbox(src, title);
      });
    });

    document.querySelectorAll('[data-toggle-pins]').forEach(function (btn) {
      btn.addEventListener('click', function () {
        const fig = btn.closest('.ui-figure');
        if (!fig) return;
        const hidden = fig.classList.toggle('pins-hidden');
        btn.setAttribute('aria-pressed', hidden ? 'false' : 'true');
        btn.textContent = hidden ? 'Hiện chú thích số' : 'Ẩn chú thích số';
      });
    });
  }

  /* ---------- Quick Glossary Drawer ---------- */
  function initGlossaryDrawer() {
    const backdrop = document.getElementById('glossaryBackdrop');
    const triggers = document.querySelectorAll('[data-open-glossary]');
    const closeBtn = document.getElementById('glossaryCloseBtn');
    const searchInput = document.getElementById('glossarySearchInput');
    const bodyEl = document.getElementById('glossaryBody');
    const tabBtns = Array.from(document.querySelectorAll('.glossary-tab[data-glossary-tab]'));

    if (!backdrop || !bodyEl) return;
    const data = window.MXPRO_GLOSSARY || { terms: [], statuses: [], pairs: [] };
    let activeTab = 'terms';

    function escapeHtml(s) {
      return (s || '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
    }

    function render() {
      const q = (window.MXProSearch ? window.MXProSearch.normalizeVi(searchInput.value) : searchInput.value.toLowerCase()).trim();
      const norm = function (s) {
        return window.MXProSearch ? window.MXProSearch.normalizeVi(s) : (s || '').toLowerCase();
      };

      if (activeTab === 'terms') {
        const list = data.terms.filter(function (t) {
          return !q || norm(t.en + ' ' + t.vi + ' ' + t.desc).indexOf(q) !== -1;
        });
        if (!list.length) {
          bodyEl.innerHTML = '<div class="search-empty">Không tìm thấy thuật ngữ phù hợp.</div>';
          return;
        }
        bodyEl.innerHTML = list
          .map(function (t) {
            return (
              '<div class="glossary-item">' +
              '<div class="glossary-term-row"><span class="glossary-en">' + escapeHtml(t.en) + '</span><span class="glossary-vi">' + escapeHtml(t.vi) + '</span></div>' +
              '<div class="glossary-desc">' + escapeHtml(t.desc) + '</div>' +
              '</div>'
            );
          })
          .join('');
      } else if (activeTab === 'statuses') {
        const list = (data.statuses || []).filter(function (s) {
          return !q || norm(s.name + ' ' + s.meaning + ' ' + s.guide + ' ' + s.next).indexOf(q) !== -1;
        });
        if (!list.length) {
          bodyEl.innerHTML = '<div class="search-empty">Không tìm thấy trạng thái lệnh phù hợp.</div>';
          return;
        }
        bodyEl.innerHTML = list
          .map(function (s) {
            return (
              '<div class="glossary-item">' +
              '<div class="glossary-term-row"><span class="glossary-en">' + escapeHtml(s.name) + '</span><span class="glossary-vi">' + escapeHtml(s.meaning) + '</span></div>' +
              '<div class="glossary-desc">' + escapeHtml(s.guide) + (s.confuse ? '<div style="margin-top:4px;font-size:0.8rem;color:var(--text-muted);">Lưu ý dễ nhầm: ' + escapeHtml(s.confuse) + '</div>' : '') + '</div>' +
              '</div>'
            );
          })
          .join('');
      } else {
        const risks = (data.risks || []).filter(function (r) {
          return !q || norm(r.name + ' ' + r.meaning + ' ' + r.note).indexOf(q) !== -1;
        });
        const tifs = (data.tifs || []).filter(function (t) {
          return !q || norm(t.code + ' ' + t.name + ' ' + t.desc).indexOf(q) !== -1;
        });
        if (!risks.length && !tifs.length) {
          bodyEl.innerHTML = '<div class="search-empty">Không tìm thấy mục phù hợp.</div>';
          return;
        }
        let html = '';
        if (risks.length) {
          html += '<div class="glossary-group-title">4 Mức rủi ro tài khoản (Mục Tài sản)</div>';
          html += risks
            .map(function (r) {
              return (
                '<div class="glossary-item">' +
                '<div class="glossary-term-row"><span class="glossary-en">Mức ' + escapeHtml(r.level) + ': ' + escapeHtml(r.name) + '</span></div>' +
                '<div class="glossary-desc">' + escapeHtml(r.meaning) + ' ' + escapeHtml(r.note) + '</div>' +
                '</div>'
              );
            })
            .join('');
        }
        if (tifs.length) {
          html += '<div class="glossary-group-title">5 Loại hiệu lực lệnh (Time In Force)</div>';
          html += tifs
            .map(function (t) {
              return (
                '<div class="glossary-item">' +
                '<div class="glossary-term-row"><span class="glossary-en">' + escapeHtml(t.code) + '</span><span class="glossary-vi">' + escapeHtml(t.name) + '</span></div>' +
                '<div class="glossary-desc">' + escapeHtml(t.desc) + '</div>' +
                '</div>'
              );
            })
            .join('');
        }
        bodyEl.innerHTML = html;
      }
    }

    triggers.forEach(function (t) {
      t.addEventListener('click', function () {
        backdrop.classList.add('open');
        render();
        if (searchInput) searchInput.focus();
      });
    });

    if (closeBtn) {
      closeBtn.addEventListener('click', function () {
        backdrop.classList.remove('open');
      });
    }

    backdrop.addEventListener('click', function (e) {
      if (e.target === backdrop) backdrop.classList.remove('open');
    });

    if (searchInput) {
      searchInput.addEventListener('input', render);
    }

    tabBtns.forEach(function (btn) {
      btn.addEventListener('click', function () {
        activeTab = btn.getAttribute('data-glossary-tab');
        tabBtns.forEach(function (b) {
          b.classList.toggle('active', b === btn);
        });
        render();
      });
    });

    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && backdrop.classList.contains('open')) {
        backdrop.classList.remove('open');
      }
    });
  }

  /* ---------- Interactive 6-Step Business Flow Explorer ---------- */
  function initFlowExplorer() {
    document.querySelectorAll('.flow-explorer').forEach(function (root) {
      const steps = Array.from(root.querySelectorAll('.flow-step-btn'));
      const panels = Array.from(root.querySelectorAll('.flow-step-panel'));
      if (!steps.length || !panels.length) return;

      function select(idx) {
        steps.forEach(function (btn, i) {
          const active = i === idx;
          btn.classList.toggle('active', active);
          btn.setAttribute('aria-selected', active ? 'true' : 'false');
        });
        panels.forEach(function (panel, i) {
          panel.classList.toggle('active', i === idx);
        });
      }

      steps.forEach(function (btn, idx) {
        btn.addEventListener('click', function () {
          select(idx);
        });
      });

      const prevBtn = root.querySelector('[data-flow-prev]');
      const nextBtn = root.querySelector('[data-flow-next]');
      function currentIdx() {
        return Math.max(0, steps.findIndex(function (b) { return b.classList.contains('active'); }));
      }
      if (prevBtn) {
        prevBtn.addEventListener('click', function () {
          const c = currentIdx();
          select(c > 0 ? c - 1 : steps.length - 1);
        });
      }
      if (nextBtn) {
        nextBtn.addEventListener('click', function () {
          const c = currentIdx();
          select(c < steps.length - 1 ? c + 1 : 0);
        });
      }

      select(0);
    });
  }

  /* ---------- Interactive Orders -> Fills -> Positions Stepper ---------- */
  function initTradeStepper() {
    document.querySelectorAll('.trade-stepper').forEach(function (root) {
      const pills = Array.from(root.querySelectorAll('.stepper-pill'));
      const slides = Array.from(root.querySelectorAll('.stepper-slide'));
      const prevBtn = root.querySelector('[data-step-prev]');
      const nextBtn = root.querySelector('[data-step-next]');
      const counterEl = root.querySelector('[data-step-counter]');
      if (!pills.length || !slides.length) return;

      let current = 0;

      function render(idx) {
        current = Math.max(0, Math.min(slides.length - 1, idx));
        pills.forEach(function (p, i) {
          p.classList.toggle('active', i === current);
          p.classList.toggle('done', i < current);
        });
        slides.forEach(function (s, i) {
          s.classList.toggle('active', i === current);
        });
        if (prevBtn) prevBtn.disabled = current === 0;
        if (nextBtn) nextBtn.disabled = current === slides.length - 1;
        if (counterEl) counterEl.textContent = 'Bước ' + (current + 1) + ' / ' + slides.length;
      }

      pills.forEach(function (p, i) {
        p.addEventListener('click', function () { render(i); });
      });
      if (prevBtn) prevBtn.addEventListener('click', function () { render(current - 1); });
      if (nextBtn) nextBtn.addEventListener('click', function () { render(current + 1); });

      render(0);
    });
  }

  /* ---------- Case Study Category Filter (Chapter 06) ---------- */
  function initCaseFilter() {
    const bar = document.getElementById('caseFilterBar');
    if (!bar) return;
    const btns = Array.from(bar.querySelectorAll('[data-case-cat]'));
    const cards = Array.from(document.querySelectorAll('.case-study-card[data-case-category]'));
    const countEl = document.getElementById('caseFilterCount');

    function apply(cat) {
      let shown = 0;
      cards.forEach(function (c) {
        const match = cat === 'all' || c.getAttribute('data-case-category') === cat;
        c.style.display = match ? '' : 'none';
        if (match) shown++;
      });
      if (countEl) countEl.textContent = 'Đang hiển thị ' + shown + '/' + cards.length + ' tình huống';
    }

    btns.forEach(function (btn) {
      btn.addEventListener('click', function () {
        btns.forEach(function (b) { b.classList.toggle('active', b === btn); });
        apply(btn.getAttribute('data-case-cat'));
      });
    });
  }

  /* ---------- Live Table Filter (Chapter 07) ---------- */
  function initTableFilter() {
    document.querySelectorAll('.table-filter-input[data-filter-table]').forEach(function (input) {
      const targetId = input.getAttribute('data-filter-table');
      const table = document.getElementById(targetId);
      if (!table) return;
      const rows = Array.from(table.querySelectorAll('tbody tr'));
      const countEl = document.querySelector('[data-filter-count="' + targetId + '"]');

      input.addEventListener('input', function () {
        const norm = function (s) {
          return window.MXProSearch ? window.MXProSearch.normalizeVi(s) : (s || '').toLowerCase();
        };
        const q = norm(input.value).trim();
        let shown = 0;
        rows.forEach(function (row) {
          const match = !q || norm(row.textContent).indexOf(q) !== -1;
          row.style.display = match ? '' : 'none';
          if (match) shown++;
        });
        if (countEl) countEl.textContent = shown + '/' + rows.length + ' mục';
      });
    });
  }

  /* ---------- Interactive Checklists ---------- */
  function initChecklists() {
    document.querySelectorAll('.checklist-item input[type="checkbox"]').forEach(function (cb) {
      cb.addEventListener('change', function () {
        const li = cb.closest('.checklist-item');
        if (li) li.classList.toggle('checked', cb.checked);
      });
    });
  }

  document.addEventListener('DOMContentLoaded', function () {
    initTheme();
    initPresentationMode();
    initSidebar();
    initTocScrollSpy();
    initCodeCopy();
    renderMermaidDiagrams();
    initImageFigures();
    initGlossaryDrawer();
    initFlowExplorer();
    initTradeStepper();
    initCaseFilter();
    initTableFilter();
    initChecklists();
    if (window.MXProProgress) window.MXProProgress.init();
    if (window.MXProSearch) window.MXProSearch.init();
    if (window.MXProQuiz) window.MXProQuiz.init();
  });
})();
