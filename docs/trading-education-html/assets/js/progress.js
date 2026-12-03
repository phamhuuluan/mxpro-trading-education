/* ==========================================================================
   MXPro Trading Academy — Learning Progress Tracker (LocalStorage)
   ========================================================================== */
(function () {
  const STORAGE_KEY = 'mxpro_edu_progress_v2';
  const CHAPTER_META = [
    { id: '00-tong-quan', num: '00', title: 'Tổng quan giáo trình', time: '10 phút', href: 'chapters/00-tong-quan.html', desc: 'Bức tranh toàn cảnh 6 bước giao dịch và 4 chân lý cốt lõi.' },
    { id: '01-kien-thuc-trading', num: '01', title: 'Kiến thức Trading từ con số 0', time: '25 phút', href: 'chapters/01-kien-thuc-trading.html', desc: 'Buy/Sell, Long/Short/Flat, Order – Fill – Position, Ký quỹ và P&L.' },
    { id: '02-so-lenh-orders', num: '02', title: 'Hiểu về Sổ lệnh (Orders)', time: '30 phút', href: 'chapters/02-so-lenh-orders.html', desc: 'Quy trình đặt lệnh, 4 loại lệnh MXPro, Sửa/Hủy và 11 trạng thái.' },
    { id: '03-quan-ly-vi-the', num: '03', title: 'Hiểu về Vị thế (Positions)', time: '30 phút', href: 'chapters/03-quan-ly-vi-the.html', desc: 'Vòng đời vị thế, khối lượng khả dụng, giá bình quân, P&L và đóng vị thế.' },
    { id: '04-moi-quan-he-orders-positions', num: '04', title: 'Orders – Fills – Positions', time: '25 phút', href: 'chapters/04-moi-quan-he-orders-positions.html', desc: 'Trọng tâm giáo trình: sơ đồ quan hệ và ví dụ 7 bước xuyên suốt.' },
    { id: '05-mxpro-thuc-te', num: '05', title: 'Cách MXPro vận hành thực tế', time: '20 phút', href: 'chapters/05-mxpro-thuc-te.html', desc: 'Bản đồ màn hình MXPro, quy trình đóng vị thế, MXV/ACM vs Futures.' },
    { id: '06-tinh-huong-thuc-te', num: '06', title: '16 Tình huống thực tế', time: '30 phút', href: 'chapters/06-tinh-huong-thuc-te.html', desc: '16 Case Study có bảng Trước – Sau thao tác và bài học ghi nhớ.' },
    { id: '07-trang-thai-va-thuat-ngu', num: '07', title: 'Trạng thái & Thuật ngữ', time: '15 phút', href: 'chapters/07-trang-thai-va-thuat-ngu.html', desc: 'Tra cứu 11 trạng thái lệnh, 4 mức rủi ro, 5 hiệu lực lệnh và 22 thuật ngữ.' },
    { id: '08-seminar', num: '08', title: 'Kịch bản Seminar & Q&A', time: '30 phút', href: 'chapters/08-seminar.html', desc: 'Kịch bản trình bày 55 phút và 12 câu hỏi thường gặp kèm đáp án mẫu.' },
    { id: '09-bai-tap-va-cheat-sheet', num: '09', title: 'Ôn tập & Cheat Sheet', time: '20 phút', href: 'chapters/09-bai-tap-va-cheat-sheet.html', desc: '20 câu trắc nghiệm tương tác, 10 tự luận, 10 tình huống và Cheat Sheet.' }
  ];
  const CHAPTER_IDS = CHAPTER_META.map(function (c) { return c.id; });

  const STATUS_LABELS = {
    not_started: 'Chưa học',
    in_progress: 'Đang học',
    completed: 'Đã hoàn thành'
  };

  function loadProgress() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (!raw) return {};
      const parsed = JSON.parse(raw);
      return parsed && typeof parsed === 'object' ? parsed : {};
    } catch (e) {
      return {};
    }
  }

  function saveProgress(data) {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(data));
    } catch (e) {
      // Ignore storage quota / private mode errors
    }
  }

  function getStatus(chapterId) {
    const data = loadProgress();
    return data[chapterId] || 'not_started';
  }

  function setStatus(chapterId, status) {
    if (!STATUS_LABELS[status]) return;
    const data = loadProgress();
    data[chapterId] = status;
    saveProgress(data);
    renderAllProgressUI();
  }

  function getSummary() {
    const data = loadProgress();
    let completed = 0;
    let inProgress = 0;
    CHAPTER_IDS.forEach(function (id) {
      const s = data[id] || 'not_started';
      if (s === 'completed') completed++;
      else if (s === 'in_progress') inProgress++;
    });
    const total = CHAPTER_IDS.length;
    const pct = Math.round((completed / total) * 100);
    return { total, completed, inProgress, notStarted: total - completed - inProgress, pct };
  }

  function renderAllProgressUI() {
    const data = loadProgress();
    const summary = getSummary();

    // Update sidebar progress bar
    document.querySelectorAll('[data-progress-pct]').forEach(function (el) {
      el.textContent = summary.pct + '%';
    });
    document.querySelectorAll('[data-progress-bar]').forEach(function (el) {
      el.style.width = summary.pct + '%';
    });
    document.querySelectorAll('[data-progress-meta]').forEach(function (el) {
      el.textContent =
        summary.completed + '/' + summary.total + ' hoàn thành' +
        (summary.inProgress > 0 ? ' • ' + summary.inProgress + ' đang học' : '');
    });

    // Update sidebar dots
    document.querySelectorAll('.nav-status-dot[data-chapter-id]').forEach(function (dot) {
      const id = dot.getAttribute('data-chapter-id');
      const status = data[id] || 'not_started';
      dot.setAttribute('data-status', status);
      dot.setAttribute('title', STATUS_LABELS[status]);
    });

    // Update chapter cards on index page
    document.querySelectorAll('.chapter-card-status[data-chapter-id]').forEach(function (badge) {
      const id = badge.getAttribute('data-chapter-id');
      const status = data[id] || 'not_started';
      badge.setAttribute('data-status', status);
      badge.textContent = STATUS_LABELS[status];
    });

    // Update recommended next chapter on overview page
    const nextBanner = document.getElementById('nextChapterBanner');
    if (nextBanner) {
      let target = CHAPTER_META.find(function (c) { return (data[c.id] || 'not_started') === 'in_progress'; });
      let label = 'Đang học dở — Tiếp tục ngay';
      let btnText = 'Tiếp tục học →';
      if (!target) {
        target = CHAPTER_META.find(function (c) { return (data[c.id] || 'not_started') === 'not_started'; });
        label = summary.completed === 0 ? 'Gợi ý bắt đầu' : 'Chương nên học tiếp theo';
        btnText = 'Học chương này →';
      }
      if (!target) {
        target = CHAPTER_META[CHAPTER_META.length - 1];
        label = 'Bạn đã hoàn thành toàn bộ 10 chương!';
        btnText = 'Làm lại trắc nghiệm ôn tập →';
      }
      const lblEl = nextBanner.querySelector('[data-next-label]');
      const titleEl = nextBanner.querySelector('[data-next-title]');
      const descEl = nextBanner.querySelector('[data-next-desc]');
      const linkEl = nextBanner.querySelector('[data-next-link]');
      if (lblEl) lblEl.textContent = label;
      if (titleEl) titleEl.textContent = 'Chương ' + target.num + ': ' + target.title + ' (' + target.time + ')';
      if (descEl) descEl.textContent = target.desc;
      if (linkEl) {
        linkEl.setAttribute('href', target.href);
        linkEl.textContent = btnText;
      }
    }

    // Update chapter status toggle buttons
    const currentId = document.body.getAttribute('data-chapter-id');
    if (currentId) {
      const currentStatus = data[currentId] || 'not_started';
      document.querySelectorAll('.progress-status-btn[data-set-status]').forEach(function (btn) {
        const s = btn.getAttribute('data-set-status');
        btn.classList.toggle('active', s === currentStatus);
      });
    }
  }

  function initProgress() {
    const currentId = document.body.getAttribute('data-chapter-id');
    // Auto-mark as in_progress on first visit if still not_started
    if (currentId && CHAPTER_IDS.indexOf(currentId) !== -1) {
      const current = getStatus(currentId);
      if (current === 'not_started') {
        setStatus(currentId, 'in_progress');
      }
    }

    // Bind status buttons
    document.querySelectorAll('.progress-status-btn[data-set-status]').forEach(function (btn) {
      btn.addEventListener('click', function () {
        if (!currentId) return;
        const targetStatus = btn.getAttribute('data-set-status');
        setStatus(currentId, targetStatus);
      });
    });

    // Reset progress button (if present on index)
    const resetBtn = document.getElementById('resetProgressBtn');
    if (resetBtn) {
      resetBtn.addEventListener('click', function () {
        if (confirm('Bạn có chắc muốn đặt lại toàn bộ tiến độ học tập về "Chưa học"?')) {
          saveProgress({});
          renderAllProgressUI();
        }
      });
    }

    renderAllProgressUI();
  }

  window.MXProProgress = {
    getStatus: getStatus,
    setStatus: setStatus,
    getSummary: getSummary,
    renderAllProgressUI: renderAllProgressUI,
    init: initProgress
  };
})();
