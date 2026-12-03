/* ==========================================================================
   MXPro Trading Academy — Interactive Quiz & Practice Engine
   ========================================================================== */
(function () {
  const QUIZ_STORAGE_KEY = 'mxpro_edu_quiz_v2';

  function loadQuizState() {
    try {
      const raw = localStorage.getItem(QUIZ_STORAGE_KEY);
      if (!raw) return { answers: {}, checked: {} };
      const parsed = JSON.parse(raw);
      return {
        answers: (parsed && parsed.answers) || {},
        checked: (parsed && parsed.checked) || {}
      };
    } catch (e) {
      return { answers: {}, checked: {} };
    }
  }

  function saveQuizState(state) {
    try {
      localStorage.setItem(QUIZ_STORAGE_KEY, JSON.stringify(state));
    } catch (e) {}
  }

  function initQuiz() {
    const container = document.getElementById('interactiveQuiz');
    if (!container) return;

    const cards = Array.from(container.querySelectorAll('.quiz-card'));
    const scoreNumEl = document.getElementById('quizScoreNum');
    const scoreDetailEl = document.getElementById('quizScoreDetail');
    const submitAllBtn = document.getElementById('quizSubmitAll');
    const resetBtn = document.getElementById('quizResetAll');
    const filterBtns = Array.from(document.querySelectorAll('.quiz-filter-btn[data-quiz-filter]'));

    let state = loadQuizState();
    let currentFilter = 'all';

    function renderCard(card) {
      const qid = card.getAttribute('data-qid');
      const correctAns = card.getAttribute('data-correct');
      const chosen = state.answers[qid] || null;
      const isChecked = !!state.checked[qid];

      const options = card.querySelectorAll('.quiz-option');
      const expEl = card.querySelector('.quiz-explanation');
      const checkBtn = card.querySelector('.quiz-check-single');

      card.classList.remove('state-correct', 'state-wrong');

      options.forEach(function (opt) {
        const letter = opt.getAttribute('data-option');
        opt.classList.remove('selected', 'correct', 'wrong');
        opt.disabled = isChecked;

        if (!isChecked) {
          if (chosen === letter) opt.classList.add('selected');
        } else {
          if (letter === correctAns) opt.classList.add('correct');
          else if (letter === chosen && chosen !== correctAns) opt.classList.add('wrong');
        }
      });

      if (isChecked) {
        const isRight = chosen === correctAns;
        card.classList.add(isRight ? 'state-correct' : 'state-wrong');
        if (expEl) {
          expEl.classList.add('visible');
          expEl.classList.toggle('is-correct', isRight);
          expEl.classList.toggle('is-wrong', !isRight);
        }
        if (checkBtn) {
          checkBtn.textContent = isRight ? '✓ Chính xác' : '✗ Chưa đúng';
          checkBtn.disabled = true;
        }
      } else {
        if (expEl) {
          expEl.classList.remove('visible', 'is-correct', 'is-wrong');
        }
        if (checkBtn) {
          checkBtn.textContent = 'Kiểm tra câu này';
          checkBtn.disabled = !chosen;
        }
      }
    }

    function updateSummary() {
      const total = cards.length;
      let answered = 0;
      let checked = 0;
      let correct = 0;

      cards.forEach(function (card) {
        const qid = card.getAttribute('data-qid');
        const correctAns = card.getAttribute('data-correct');
        if (state.answers[qid]) answered++;
        if (state.checked[qid]) {
          checked++;
          if (state.answers[qid] === correctAns) correct++;
        }
      });

      if (scoreNumEl) {
        scoreNumEl.textContent = correct + '/' + total;
      }
      if (scoreDetailEl) {
        if (checked === 0) {
          scoreDetailEl.textContent = 'Đã chọn ' + answered + '/' + total + ' câu • Chưa chấm điểm';
        } else {
          const pct = Math.round((correct / total) * 100);
          scoreDetailEl.textContent =
            'Đã chấm ' + checked + '/' + total + ' câu • Đúng ' + correct + ' (' + pct + '%)';
        }
      }
      applyFilter();
    }

    function applyFilter() {
      cards.forEach(function (card) {
        const qid = card.getAttribute('data-qid');
        const correctAns = card.getAttribute('data-correct');
        const chosen = state.answers[qid];
        const isChecked = !!state.checked[qid];

        let show = true;
        if (currentFilter === 'unanswered') {
          show = !chosen;
        } else if (currentFilter === 'wrong') {
          show = isChecked && chosen !== correctAns;
        } else if (currentFilter === 'correct') {
          show = isChecked && chosen === correctAns;
        }
        card.style.display = show ? '' : 'none';
      });
    }

    // Bind card interactions
    cards.forEach(function (card) {
      const qid = card.getAttribute('data-qid');
      card.querySelectorAll('.quiz-option').forEach(function (opt) {
        opt.addEventListener('click', function () {
          if (state.checked[qid]) return;
          state.answers[qid] = opt.getAttribute('data-option');
          saveQuizState(state);
          renderCard(card);
          updateSummary();
        });
      });

      const checkBtn = card.querySelector('.quiz-check-single');
      if (checkBtn) {
        checkBtn.addEventListener('click', function () {
          if (!state.answers[qid]) return;
          state.checked[qid] = true;
          saveQuizState(state);
          renderCard(card);
          updateSummary();
        });
      }

      renderCard(card);
    });

    if (submitAllBtn) {
      submitAllBtn.addEventListener('click', function () {
        cards.forEach(function (card) {
          const qid = card.getAttribute('data-qid');
          state.checked[qid] = true;
          renderCard(card);
        });
        saveQuizState(state);
        updateSummary();
        container.scrollIntoView({ behavior: 'smooth', block: 'start' });
      });
    }

    if (resetBtn) {
      resetBtn.addEventListener('click', function () {
        state = { answers: {}, checked: {} };
        saveQuizState(state);
        currentFilter = 'all';
        filterBtns.forEach(function (b) {
          b.classList.toggle('active', b.getAttribute('data-quiz-filter') === 'all');
        });
        cards.forEach(renderCard);
        updateSummary();
      });
    }

    filterBtns.forEach(function (btn) {
      btn.addEventListener('click', function () {
        currentFilter = btn.getAttribute('data-quiz-filter');
        filterBtns.forEach(function (b) {
          b.classList.toggle('active', b === btn);
        });
        applyFilter();
      });
    });

    updateSummary();
  }

  function initPracticeReveals() {
    document.querySelectorAll('.practice-card').forEach(function (card) {
      const btn = card.querySelector('.practice-toggle-btn');
      if (!btn) return;
      btn.addEventListener('click', function () {
        const revealed = card.classList.toggle('revealed');
        btn.textContent = revealed ? 'Ẩn gợi ý đáp án' : 'Xem gợi ý đáp án';
      });
    });

    document.querySelectorAll('[data-practice-toggle-all]').forEach(function (btn) {
      btn.addEventListener('click', function () {
        const groupId = btn.getAttribute('data-practice-toggle-all');
        const group = document.getElementById(groupId);
        if (!group) return;
        const cards = Array.from(group.querySelectorAll('.practice-card'));
        const allOpen = cards.every(function (c) {
          return c.classList.contains('revealed');
        });
        cards.forEach(function (c) {
          c.classList.toggle('revealed', !allOpen);
          const b = c.querySelector('.practice-toggle-btn');
          if (b) b.textContent = !allOpen ? 'Ẩn gợi ý đáp án' : 'Xem gợi ý đáp án';
        });
        btn.textContent = !allOpen ? 'Ẩn tất cả đáp án' : 'Mở tất cả đáp án';
      });
    });
  }

  window.MXProQuiz = {
    init: function () {
      initQuiz();
      initPracticeReveals();
    }
  };
})();
