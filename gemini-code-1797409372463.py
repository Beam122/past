html_content = r"""<!DOCTYPE html>
<html lang="th">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Past Simple: Regular Verbs (ม.4) — แปลกใหม่ • ทำซ้ำ • ใช้จริง</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Prompt:wght@400;500;600;700&display=swap" rel="stylesheet" />
  <style>
    :root {
      --bg-canvas: #f8fafc;
      --surface-card: #ffffff;
      --ink-main: #0f172a;
      --ink-muted: #475569;
    }

    * {
      box-sizing: border-box;
    }

    body {
      margin: 0;
      min-height: 100vh;
      font-family: 'Prompt', 'Plus Jakarta Sans', sans-serif;
      color: var(--ink-main);
      background-color: var(--bg-canvas);
      background-image:
        radial-gradient(circle at 12% 10%, rgba(14, 165, 233, 0.11), transparent 36%),
        radial-gradient(circle at 88% 12%, rgba(245, 158, 11, 0.12), transparent 38%),
        radial-gradient(circle at 50% 95%, rgba(16, 185, 129, 0.09), transparent 44%);
    }

    .font-display {
      font-family: 'Fredoka', 'Prompt', sans-serif;
    }

    .font-en {
      font-family: 'Plus Jakarta Sans', 'Prompt', sans-serif;
    }

    .card-elevated {
      background: var(--surface-card);
      border: 1.5px solid #e2e8f0;
      box-shadow: 0 10px 28px -12px rgba(15, 23, 42, 0.1), 0 2px 6px -1px rgba(15, 23, 42, 0.05);
    }

    .btn-tactile {
      transition: transform 0.12s ease, box-shadow 0.12s ease, background-color 0.15s ease;
    }

    .btn-tactile:active:not(:disabled) {
      transform: translateY(2px);
    }

    @keyframes popIn {
      0% { opacity: 0; transform: scale(0.96) translateY(6px); }
      100% { opacity: 1; transform: scale(1) translateY(0); }
    }

    .animate-pop {
      animation: popIn 0.24s cubic-bezier(0.22, 1, 0.36, 1);
    }

    @keyframes shakeHorizontal {
      0%, 100% { transform: translateX(0); }
      25% { transform: translateX(-6px); }
      75% { transform: translateX(6px); }
    }

    .animate-shake {
      animation: shakeHorizontal 0.28s ease-in-out;
    }

    /* Custom subtle scrollbar */
    ::-webkit-scrollbar {
      width: 8px;
      height: 8px;
    }
    ::-webkit-scrollbar-track {
      background: #f1f5f9;
      border-radius: 999px;
    }
    ::-webkit-scrollbar-thumb {
      background: #cbd5e1;
      border-radius: 999px;
    }
    ::-webkit-scrollbar-thumb:hover {
      background: #94a3b8;
    }
  </style>
</head>
<body class="antialiased selection:bg-sky-200 selection:text-sky-950">

  <!-- Top Lesson Header & Free-Running Stopwatch -->
  <header class="sticky top-0 z-30 bg-white/95 backdrop-blur-md border-b border-slate-200/90 shadow-xs">
    <div class="max-w-7xl mx-auto px-3 sm:px-6 py-2.5 flex flex-col lg:flex-row lg:items-center lg:justify-between gap-2.5">

      <div class="flex flex-wrap items-center gap-2">
        <div class="flex items-center gap-2 pr-1">
          <div class="w-9 h-9 rounded-xl bg-gradient-to-br from-sky-500 to-indigo-600 text-white flex items-center justify-center font-display font-bold text-lg shadow-sm">
            ED
          </div>
          <div>
            <div class="flex items-center gap-1.5 flex-wrap">
              <span class="font-display font-bold text-base sm:text-lg text-slate-900">Past Simple: Regular Verbs</span>
              <span class="px-2 py-0.5 rounded-full text-[11px] font-bold bg-indigo-100 text-indigo-800 border border-indigo-200">
                ม.4 (Grade 10)
              </span>
              <span class="px-2 py-0.5 rounded-full text-[11px] font-bold bg-emerald-100 text-emerald-800 border border-emerald-200">
                ไม่จำกัดเวลา
              </span>
            </div>
            <div class="flex flex-wrap items-center gap-x-3 gap-y-0.5 text-[11px] sm:text-xs text-slate-600 mt-0.5">
              <span><strong class="text-sky-700">Grammar:</strong> <span class="font-en font-semibold">Subject + Verb-ed</span> (Affirmative)</span>
              <span><strong class="text-amber-700">Pronunciation:</strong> <span class="font-en font-semibold">/t/ • /d/ • /ɪd/</span></span>
              <span><strong class="text-rose-700">Speaking:</strong> เล่าเหตุการณ์/ประสบการณ์ในอดีต</span>
            </div>
          </div>
        </div>
      </div>

      <div class="flex flex-wrap items-center justify-between sm:justify-end gap-2">
        <div class="flex items-center gap-1.5 bg-slate-100 border border-slate-200/90 rounded-2xl px-2.5 py-1.5">
          <div class="flex flex-col leading-none mr-1">
            <span class="text-[10px] font-semibold text-slate-500 uppercase tracking-wider">Clock</span>
            <span id="timerStageLabel" class="text-[11px] font-bold text-emerald-700"></span>
          </div>
          <div id="timerDisplay" class="font-display text-lg sm:text-xl font-bold text-slate-900 tabular-nums px-1.5">
            00:00
          </div>
          <button id="timerStartPauseBtn" type="button" title="เริ่มหรือหยุดนับเวลา (Space)"
            class="px-2.5 py-1 rounded-xl text-xs font-bold bg-sky-600 hover:bg-sky-700 text-white shadow-xs transition cursor-pointer">
            เริ่ม
          </button>
          <button id="timerResetBtn" type="button" title="รีเซ็ตเวลาเป็น 00:00"
            class="px-2.5 py-1 rounded-xl text-xs font-semibold bg-white hover:bg-slate-50 text-slate-700 border border-slate-300 transition cursor-pointer">
            รีเซ็ต
          </button>
        </div>
      </div>
    </div>
  </header>

  <main class="max-w-7xl mx-auto px-3 sm:px-6 pt-4 pb-12 space-y-5">

    <!-- 3-Stage Navigation -->
    <nav aria-label="ขั้นตอนการเล่นเกม 3 ขั้นตอน" class="grid grid-cols-1 md:grid-cols-3 gap-3">
      <button id="tabStage1" type="button" data-stage="1"
        class="stage-tab group text-left p-3.5 sm:p-4 rounded-2xl border-2 transition-all cursor-pointer flex items-start gap-3.5 bg-white border-amber-400 ring-2 ring-amber-400/25 shadow-sm">
        <div class="w-11 h-11 rounded-2xl bg-amber-400 text-slate-950 font-display font-bold text-lg flex items-center justify-center shrink-0 shadow-xs">
          1
        </div>
        <div class="min-w-0 flex-1">
          <div class="flex items-center justify-between gap-2">
            <span class="text-xs font-bold uppercase tracking-wider text-amber-700">Stage 1</span>
            <span class="text-[11px] font-semibold px-2 py-0.5 rounded-full bg-amber-100 text-amber-900">แลกเปลี่ยนข้อมูล</span>
          </div>
          <div class="font-display font-bold text-base sm:text-lg text-slate-900 mt-0.5">
            แปลกใหม่ <span class="text-sm font-en font-semibold text-slate-500">(New &amp; Fun)</span>
          </div>
          <p class="text-xs text-slate-600 line-clamp-1 mt-0.5">สุ่มบัตรคำกริยา • ออกเสียง -ed • แต่งประโยคของตน • แลกเปลี่ยนกับเพื่อน</p>
        </div>
      </button>

      <button id="tabStage2" type="button" data-stage="2"
        class="stage-tab group text-left p-3.5 sm:p-4 rounded-2xl border-2 transition-all cursor-pointer flex items-start gap-3.5 bg-white/80 hover:bg-white border-slate-200 hover:border-sky-300">
        <div class="w-11 h-11 rounded-2xl bg-sky-100 group-hover:bg-sky-500 group-hover:text-white text-sky-700 font-display font-bold text-lg flex items-center justify-center shrink-0 transition-colors">
          2
        </div>
        <div class="min-w-0 flex-1">
          <div class="flex items-center justify-between gap-2">
            <span class="text-xs font-bold uppercase tracking-wider text-sky-700">Stage 2</span>
            <span class="text-[11px] font-semibold px-2 py-0.5 rounded-full bg-sky-100 text-sky-900">โครงสร้าง &amp; เสียง</span>
          </div>
          <div class="font-display font-bold text-base sm:text-lg text-slate-900 mt-0.5">
            ทำซ้ำ <span class="text-sm font-en font-semibold text-slate-500">(Repeat &amp; Practice)</span>
          </div>
          <p class="text-xs text-slate-600 line-clamp-1 mt-0.5">อ่านประโยคตัวอย่าง • แยกเสียง /t/ /d/ /ɪd/ • ปรับเป็นข้อมูลของตนเอง</p>
        </div>
      </button>

      <button id="tabStage3" type="button" data-stage="3"
        class="stage-tab group text-left p-3.5 sm:p-4 rounded-2xl border-2 transition-all cursor-pointer flex items-start gap-3.5 bg-white/80 hover:bg-white border-slate-200 hover:border-emerald-300">
        <div class="w-11 h-11 rounded-2xl bg-emerald-100 group-hover:bg-emerald-500 group-hover:text-white text-emerald-700 font-display font-bold text-lg flex items-center justify-center shrink-0 transition-colors">
          3
        </div>
        <div class="min-w-0 flex-1">
          <div class="flex items-center justify-between gap-2">
            <span class="text-xs font-bold uppercase tracking-wider text-emerald-700">Stage 3</span>
            <span class="text-[11px] font-semibold px-2 py-0.5 rounded-full bg-emerald-100 text-emerald-900">แต่งโครงสร้างเอง</span>
          </div>
          <div class="font-display font-bold text-base sm:text-lg text-slate-900 mt-0.5">
            ใช้จริง <span class="text-sm font-en font-semibold text-slate-500">(Real Communication)</span>
          </div>
          <p class="text-xs text-slate-600 line-clamp-1 mt-0.5">สัมภาษณ์คู่ • พิมพ์โครงสร้างประโยคเอง • รวมเรื่องสั้น • เล่าให้เพื่อนฟัง</p>
        </div>
      </button>
    </nav>

    <!-- Quick Activity Bar & Keyboard Shortcuts -->
    <div class="flex flex-wrap items-center justify-between gap-2 px-3.5 py-2 rounded-xl bg-slate-900 text-slate-200 text-xs">
      <div class="flex flex-wrap items-center gap-2">
        <span class="px-2 py-0.5 rounded bg-sky-500/20 text-sky-300 font-semibold">Past Simple (-ed)</span>
        <span>สุ่มคำกริยา ฝึกออกเสียงท้าย <code class="font-en text-amber-300">-ed</code> แต่งประโยค และสัมภาษณ์เล่าเรื่องสั้นกับเพื่อน</span>
      </div>
      <div class="hidden sm:flex items-center gap-2 text-slate-400">
        <span>คีย์ลัด:</span>
        <kbd class="px-1.5 py-0.5 rounded bg-slate-800 text-slate-200 font-en text-[11px]">1</kbd>
        <kbd class="px-1.5 py-0.5 rounded bg-slate-800 text-slate-200 font-en text-[11px]">2</kbd>
        <kbd class="px-1.5 py-0.5 rounded bg-slate-800 text-slate-200 font-en text-[11px]">3</kbd>
        <span>เปลี่ยนขั้น</span>
        <span>•</span>
        <kbd class="px-1.5 py-0.5 rounded bg-slate-800 text-slate-200 font-en text-[11px]">R</kbd>
        <span>สุ่มการ์ด</span>
      </div>
    </div>

    <!-- STAGE 1: แปลกใหม่ (NEW & FUN) -->
    <section id="stage1Panel" class="stage-panel animate-pop space-y-5">
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-5">

        <div class="lg:col-span-7 card-elevated rounded-3xl p-5 sm:p-6 flex flex-col justify-between gap-5">
          <div>
            <div class="flex flex-wrap items-center justify-between gap-2 pb-3 border-b border-slate-100">
              <div>
                <span class="text-xs font-bold text-amber-600 uppercase tracking-wider">ขั้นที่ 1 • แปลกใหม่ (New &amp; Fun)</span>
                <h2 class="font-display text-xl sm:text-2xl font-bold text-slate-900">สุ่มบัตรคำกริยา &amp; ฝึกออกเสียง -ed</h2>
              </div>

              <div class="flex flex-wrap items-center gap-1" id="soundFilterGroup">
                <button type="button" data-filter="all" class="sound-filter-btn px-2.5 py-1 rounded-xl text-xs font-bold bg-slate-900 text-white cursor-pointer">
                  ทั้งหมด (18)
                </button>
                <button type="button" data-filter="/t/" class="sound-filter-btn px-2.5 py-1 rounded-xl text-xs font-en font-bold bg-rose-50 hover:bg-rose-100 text-rose-700 border border-rose-200 cursor-pointer">
                  /t/
                </button>
                <button type="button" data-filter="/d/" class="sound-filter-btn px-2.5 py-1 rounded-xl text-xs font-en font-bold bg-sky-50 hover:bg-sky-100 text-sky-700 border border-sky-200 cursor-pointer">
                  /d/
                </button>
                <button type="button" data-filter="/ɪd/" class="sound-filter-btn px-2.5 py-1 rounded-xl text-xs font-en font-bold bg-emerald-50 hover:bg-emerald-100 text-emerald-700 border border-emerald-200 cursor-pointer">
                  /ɪd/
                </button>
              </div>
            </div>

            <div id="verbSpinnerCard" class="mt-5 rounded-3xl bg-gradient-to-br from-slate-900 via-slate-800 to-indigo-950 text-white p-5 sm:p-6 relative overflow-hidden shadow-md">
              <div class="absolute -right-8 -top-8 w-36 h-36 rounded-full bg-amber-400/15 blur-xl pointer-events-none"></div>
              <div class="absolute -left-8 -bottom-8 w-36 h-36 rounded-full bg-sky-400/15 blur-xl pointer-events-none"></div>

              <div class="relative z-10 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
                <div>
                  <div class="flex items-center gap-2 flex-wrap">
                    <span id="cardSoundBadge" class="font-en px-3 py-1 rounded-full text-sm font-extrabold bg-amber-400 text-slate-950 shadow-xs">
                      /t/
                    </span>
                    <span id="cardThaiMeaning" class="text-sm font-medium text-sky-200">
                      ดู / ชม
                    </span>
                  </div>

                  <div class="mt-3 flex items-baseline gap-3 flex-wrap">
                    <span class="text-xs font-en uppercase tracking-wider text-slate-400">Base:</span>
                    <span id="cardBaseVerb" class="font-en text-xl sm:text-2xl font-semibold text-slate-300">watch</span>
                    <span class="text-slate-500 font-bold">→</span>
                    <span id="cardPastVerb" class="font-en text-3xl sm:text-4xl font-extrabold text-amber-300 tracking-tight">watched</span>
                  </div>

                  <p id="cardSoundRuleHint" class="text-xs text-slate-300 mt-2">
                    ลงท้ายด้วยเสียงไม่ก้อง (ช /ch/) จึงออกเสียงท้ายเป็น <span class="font-en font-bold text-amber-300">/t/</span>
                  </p>
                </div>

                <div class="flex sm:flex-col items-center sm:items-end justify-between gap-2 shrink-0">
                  <button id="speakVerbBtn" type="button"
                    class="btn-tactile px-4 py-2.5 rounded-2xl bg-sky-500 hover:bg-sky-400 text-slate-950 font-bold text-sm flex items-center gap-2 shadow-sm cursor-pointer">
                    <span>🔊</span>
                    <span>ฟังเสียง</span>
                  </button>
                  <span id="speechStatusNote" class="text-[11px] text-slate-400 text-right">
                    ออกเสียงพร้อมกันดังๆ
                  </span>
                </div>
              </div>

              <div class="relative z-10 mt-5 pt-4 border-t border-white/15">
                <div class="text-[11px] uppercase tracking-wider text-amber-300/90 font-semibold mb-1">
                  Sentence Frame • กรอบประโยคเริ่มต้น
                </div>
                <div id="cardSentenceFrame" class="font-en text-base sm:text-lg font-semibold text-white">
                  I <span class="text-amber-300 underline decoration-amber-400/60 decoration-2 underline-offset-4">watched</span> a funny movie yesterday.
                </div>
              </div>
            </div>

            <div class="mt-4">
              <div class="text-xs font-semibold text-slate-500 mb-2">หรือคลิกเลือกคำกริยาจากคลังคำศัพท์:</div>
              <div id="verbChipBank" class="flex flex-wrap gap-1.5 max-h-28 overflow-y-auto pr-1"></div>
            </div>
          </div>

          <div class="flex flex-wrap items-center justify-between gap-3 pt-2">
            <button id="drawVerbBtn" type="button"
              class="btn-tactile flex-1 sm:flex-initial px-6 py-3 rounded-2xl bg-gradient-to-r from-amber-400 to-orange-400 hover:from-amber-500 hover:to-orange-500 text-slate-950 font-display font-bold text-base sm:text-lg shadow-sm flex items-center justify-center gap-2 cursor-pointer">
              <span>🎲</span>
              <span>สุ่มบัตรคำศัพท์ใหม่ (R)</span>
            </button>
            <button id="goStage2From1Btn" type="button"
              class="btn-tactile px-4 py-3 rounded-2xl bg-slate-900 hover:bg-slate-800 text-white text-sm font-bold flex items-center gap-1.5 cursor-pointer">
              <span>ไปขั้นที่ 2: ทำซ้ำ</span>
              <span>→</span>
            </button>
          </div>
        </div>

        <div class="lg:col-span-5 flex flex-col gap-5">
          <div class="card-elevated rounded-3xl p-5 sm:p-6 space-y-4">
            <div>
              <span class="inline-block px-2.5 py-0.5 rounded-full text-[11px] font-bold bg-emerald-100 text-emerald-800 mb-1">
                เรื่องราวของฉัน
              </span>
              <h3 class="font-display text-lg sm:text-xl font-bold text-slate-900">แต่งประโยคเกี่ยวกับตัวฉัน</h3>
              <p class="text-xs text-slate-600 mt-0.5">เติมส่วนขยายหรือเวลาในอดีตให้ตรงกับเรื่องจริงของนักเรียน</p>
            </div>

            <div class="space-y-2.5">
              <label class="block text-xs font-bold text-slate-700">
                ประโยคของฉัน (<span class="font-en text-sky-700">I + [Verb-ed] + ...</span>)
              </label>
              <div class="flex items-center gap-2">
                <span class="font-en font-bold text-sm px-3 py-2.5 rounded-xl bg-slate-100 text-slate-800 shrink-0">I</span>
                <span id="builderVerbPill" class="font-en font-extrabold text-sm px-3 py-2.5 rounded-xl bg-amber-100 text-amber-900 border border-amber-300 shrink-0">watched</span>
                <input id="personalDetailInput" type="text"
                  placeholder="เช่น a comedy show last night..."
                  class="w-full px-3.5 py-2.5 rounded-xl border border-slate-300 focus:border-sky-500 focus:ring-2 focus:ring-sky-500/20 outline-none text-sm font-en" />
              </div>

              <div class="flex flex-wrap gap-1.5 pt-1">
                <button type="button" data-snippet="yesterday evening." class="detail-chip px-2.5 py-1 rounded-lg text-xs font-en bg-slate-100 hover:bg-sky-100 text-slate-700 hover:text-sky-900 font-medium cursor-pointer">
                  + yesterday evening.
                </button>
                <button type="button" data-snippet="last weekend." class="detail-chip px-2.5 py-1 rounded-lg text-xs font-en bg-slate-100 hover:bg-sky-100 text-slate-700 hover:text-sky-900 font-medium cursor-pointer">
                  + last weekend.
                </button>
                <button type="button" data-snippet="with my family." class="detail-chip px-2.5 py-1 rounded-lg text-xs font-en bg-slate-100 hover:bg-sky-100 text-slate-700 hover:text-sky-900 font-medium cursor-pointer">
                  + with my family.
                </button>
                <button type="button" data-snippet="at home." class="detail-chip px-2.5 py-1 rounded-lg text-xs font-en bg-slate-100 hover:bg-sky-100 text-slate-700 hover:text-sky-900 font-medium cursor-pointer">
                  + at home.
                </button>
              </div>
            </div>

            <div class="p-3.5 rounded-2xl bg-sky-50/90 border border-sky-200">
              <div class="text-[11px] font-bold text-sky-800 mb-1">ประโยคพร้อมพูดกับเพื่อน:</div>
              <div id="completedPersonalSentence" class="font-en text-sm sm:text-base font-bold text-slate-900">
                I watched a funny movie yesterday.
              </div>
            </div>

            <div class="flex flex-wrap items-center justify-between gap-2 pt-1">
              <button id="saveSentenceToListBtn" type="button"
                class="btn-tactile px-4 py-2 rounded-xl bg-sky-600 hover:bg-sky-700 text-white text-xs sm:text-sm font-bold cursor-pointer">
                บันทึกประโยคนี้
              </button>
              <button id="speakPersonalBtn" type="button"
                class="btn-tactile px-3.5 py-2 rounded-xl bg-slate-100 hover:bg-slate-200 text-slate-800 text-xs sm:text-sm font-bold cursor-pointer">
                🔊 ฟังประโยคของฉัน
              </button>
            </div>

            <div class="pt-2 border-t border-slate-100">
              <div class="text-xs font-bold text-slate-600 mb-1.5">ประโยคที่บันทึกไว้เพื่อแลกเปลี่ยนกับเพื่อน:</div>
              <div id="savedSentencesContainer" class="space-y-1.5 max-h-36 overflow-y-auto"></div>
            </div>
          </div>

          <div class="rounded-3xl p-5 bg-gradient-to-br from-amber-50 to-orange-50/80 border border-amber-200/90 space-y-2">
            <div class="flex items-center justify-between">
              <span class="text-xs font-extrabold text-amber-900">💬 กติกาแลกเปลี่ยนกับเพื่อน</span>
              <span class="text-[11px] font-semibold px-2 py-0.5 rounded-full bg-amber-200/80 text-amber-950">พูดคุยคู่</span>
            </div>
            <p class="text-xs sm:text-sm text-slate-800 leading-relaxed">
              หันไปพูดประโยคของตนเองให้เพื่อนฟัง แล้วถามเพื่อนกลับว่า:
              <span class="font-en font-bold text-sky-900">“What about you? Did you <span id="swapPromptBaseVerb">watch</span> anything yesterday?”</span>
            </p>
          </div>
        </div>
      </div>
    </section>

    <!-- STAGE 2: ทำซ้ำ (REPEAT & PRACTICE) -->
    <section id="stage2Panel" class="stage-panel hidden animate-pop space-y-5">
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-5">

        <div class="lg:col-span-6 card-elevated rounded-3xl p-5 sm:p-6 space-y-5">
          <div class="flex flex-wrap items-center justify-between gap-2 pb-3 border-b border-slate-100">
            <div>
              <span class="text-xs font-bold text-sky-600 uppercase tracking-wider">ขั้นที่ 2 • ทำซ้ำ (Repeat &amp; Practice)</span>
              <h2 class="font-display text-xl sm:text-2xl font-bold text-slate-900">ฝึกโครงสร้าง &amp; ปรับเป็นข้อมูลของตน</h2>
            </div>
            <button id="nextModelBtn" type="button"
              class="btn-tactile px-3.5 py-2 rounded-xl bg-sky-100 hover:bg-sky-200 text-sky-900 text-xs font-bold cursor-pointer">
              ประโยคตัวอย่างถัดไป →
            </button>
          </div>

          <div class="p-4 sm:p-5 rounded-2xl bg-slate-900 text-white space-y-2">
            <div class="flex items-center justify-between gap-2">
              <span class="text-[11px] font-bold uppercase tracking-wider text-sky-300">Model Sentence • อ่านพร้อมกัน</span>
              <button id="speakModelBtn" type="button"
                class="px-3 py-1 rounded-xl bg-sky-500 hover:bg-sky-400 text-slate-950 text-xs font-bold cursor-pointer">
                🔊 ฟังตัวอย่าง
              </button>
            </div>
            <div id="modelSentenceDisplay" class="font-en text-lg sm:text-xl font-bold leading-snug">
              <span id="modelSubject" class="text-sky-300">We</span>
              <span id="modelVerbEd" class="text-amber-300">cleaned</span>
              <span id="modelSoundTag" class="text-xs px-2 py-0.5 rounded-full bg-white/10 text-amber-200 align-middle">(/d/)</span>
              <span id="modelDetail">our classroom yesterday</span>.
            </div>
            <p id="modelThaiTrans" class="text-xs text-slate-300">
              คำแปล: พวกเราทำความสะอาดห้องเรียนเมื่อวานนี้
            </p>
          </div>

          <div class="space-y-3 pt-1">
            <div class="flex items-center justify-between">
              <h3 class="font-display font-bold text-base sm:text-lg text-slate-900">เปลี่ยนคำศัพท์ให้เป็นข้อมูลของตนเอง</h3>
              <span class="text-[11px] font-bold px-2 py-0.5 rounded-full bg-sky-100 text-sky-800">ปรับแต่งประโยค</span>
            </div>

            <div class="grid grid-cols-1 sm:grid-cols-2 gap-2.5">
              <div>
                <label for="customSubSelect" class="block text-xs font-bold text-slate-700 mb-1">Subject (ประธาน)</label>
                <select id="customSubSelect" class="w-full px-3 py-2 rounded-xl border border-slate-300 bg-white text-sm font-en font-semibold">
                  <option value="I">I (ฉัน)</option>
                  <option value="We">We (พวกเรา)</option>
                  <option value="My friend">My friend (เพื่อนของฉัน)</option>
                  <option value="They">They (พวกเขา)</option>
                </select>
              </div>
              <div>
                <label for="customVerbSelect" class="block text-xs font-bold text-slate-700 mb-1">Regular Verb-2 (-ed)</label>
                <select id="customVerbSelect" class="w-full px-3 py-2 rounded-xl border border-slate-300 bg-white text-sm font-en font-semibold"></select>
              </div>
            </div>

            <div>
              <label for="customDetailInput" class="block text-xs font-bold text-slate-700 mb-1">รายละเอียด / เวลาในอดีต</label>
              <input id="customDetailInput" type="text" placeholder="เช่น my room last night..."
                class="w-full px-3.5 py-2 rounded-xl border border-slate-300 focus:border-sky-500 focus:ring-2 focus:ring-sky-500/20 outline-none text-sm font-en" />
            </div>

            <div class="p-3.5 rounded-2xl bg-sky-50 border border-sky-200 flex items-center justify-between gap-2">
              <div id="customAdaptedPreview" class="font-en text-sm sm:text-base font-bold text-slate-900">
                I cleaned my room last night.
              </div>
              <button id="speakCustomBtn" type="button"
                class="px-3 py-1.5 rounded-xl bg-white hover:bg-sky-100 border border-sky-300 text-sky-900 text-xs font-bold shrink-0 cursor-pointer">
                🔊 พูด
              </button>
            </div>
          </div>
        </div>

        <div class="lg:col-span-6 card-elevated rounded-3xl p-5 sm:p-6 flex flex-col justify-between gap-5">
          <div class="space-y-4">
            <div class="flex items-center justify-between gap-2 pb-3 border-b border-slate-100">
              <div>
                <span class="text-xs font-bold text-amber-600 uppercase tracking-wider">Pronunciation Check</span>
                <h3 class="font-display text-xl font-bold text-slate-900">ทายเสียงท้าย -ed: /t/ • /d/ • /ɪd/</h3>
              </div>
              <div class="text-right">
                <div class="text-[11px] font-semibold text-slate-500">คะแนนฝึกซ้ำ</div>
                <div id="drillScoreDisplay" class="font-display text-lg font-bold text-sky-700">0 / 0</div>
              </div>
            </div>

            <div class="p-5 rounded-2xl bg-gradient-to-br from-sky-50 to-indigo-50/70 border border-sky-200/80 text-center space-y-2">
              <div class="text-xs font-semibold text-slate-600">คำกริยาช่องอดีตที่ต้องจำแนกเสียง:</div>
              <div class="flex items-center justify-center gap-3 flex-wrap">
                <span id="drillBaseWord" class="font-en text-lg font-semibold text-slate-500">watch</span>
                <span class="text-slate-400">→</span>
                <span id="drillEdWord" class="font-en text-3xl sm:text-4xl font-extrabold text-slate-900">watched</span>
                <button id="speakDrillWordBtn" type="button" title="ฟังเสียงคำนี้"
                  class="px-2.5 py-1 rounded-xl bg-white hover:bg-sky-100 border border-sky-200 text-xs font-bold text-sky-800 cursor-pointer">
                  🔊
                </button>
              </div>
            </div>

            <div class="grid grid-cols-3 gap-2.5">
              <button type="button" data-answer="/t/"
                class="drill-choice-btn btn-tactile p-3.5 rounded-2xl border-2 border-rose-200 bg-rose-50/70 hover:bg-rose-100 text-rose-950 font-en font-extrabold text-lg sm:text-xl cursor-pointer">
                /t/
                <span class="block text-[11px] font-prompt font-semibold text-rose-700 mt-0.5">เสียงไม่ก้อง</span>
              </button>
              <button type="button" data-answer="/d/"
                class="drill-choice-btn btn-tactile p-3.5 rounded-2xl border-2 border-sky-200 bg-sky-50/70 hover:bg-sky-100 text-sky-950 font-en font-extrabold text-lg sm:text-xl cursor-pointer">
                /d/
                <span class="block text-[11px] font-prompt font-semibold text-sky-700 mt-0.5">เสียงก้อง</span>
              </button>
              <button type="button" data-answer="/ɪd/"
                class="drill-choice-btn btn-tactile p-3.5 rounded-2xl border-2 border-emerald-200 bg-emerald-50/70 hover:bg-emerald-100 text-emerald-950 font-en font-extrabold text-lg sm:text-xl cursor-pointer">
                /ɪd/
                <span class="block text-[11px] font-prompt font-semibold text-emerald-700 mt-0.5">ท้าย t / d</span>
              </button>
            </div>

            <div id="drillFeedbackBox" class="min-h-[68px] p-3.5 rounded-2xl bg-slate-100 border border-slate-200 text-xs sm:text-sm text-slate-700 flex items-center justify-between gap-2">
              <span id="drillFeedbackText">เลือกเสียง /t/, /d/ หรือ /ɪd/ เพื่อตรวจสอบความเข้าใจ</span>
              <button id="nextDrillBtn" type="button"
                class="hidden px-3 py-1.5 rounded-xl bg-slate-900 hover:bg-slate-800 text-white text-xs font-bold shrink-0 cursor-pointer">
                ข้อถัดไป →
              </button>
            </div>
          </div>

          <div class="flex justify-end pt-2">
            <button id="goStage3From2Btn" type="button"
              class="btn-tactile px-5 py-3 rounded-2xl bg-emerald-600 hover:bg-emerald-700 text-white text-sm font-bold flex items-center gap-1.5 cursor-pointer">
              <span>ไปขั้นที่ 3: ใช้จริง</span>
              <span>→</span>
            </button>
          </div>
        </div>
      </div>
    </section>

    <!-- STAGE 3: ใช้จริง (REAL COMMUNICATION) -->
    <section id="stage3Panel" class="stage-panel hidden animate-pop space-y-5">
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-5">

        <div class="lg:col-span-7 card-elevated rounded-3xl p-5 sm:p-6 space-y-4">
          <div class="flex flex-wrap items-center justify-between gap-3 pb-3 border-b border-slate-100">
            <div>
              <span class="text-xs font-bold text-emerald-700 uppercase tracking-wider">ขั้นที่ 3 • ใช้จริง (Real Communication)</span>
              <h2 class="font-display text-xl sm:text-2xl font-bold text-slate-900">สัมภาษณ์เพื่อน &amp; พิมพ์โครงสร้างประโยคเอง</h2>
            </div>

            <div class="flex items-center gap-2">
              <label for="partnerNameInput" class="text-xs font-bold text-slate-700 shrink-0">ชื่อเพื่อน:</label>
              <input id="partnerNameInput" type="text" value="Ploy" placeholder="ชื่อเพื่อน..."
                class="w-32 sm:w-40 px-3 py-1.5 rounded-xl border border-slate-300 focus:border-emerald-500 focus:ring-2 focus:ring-emerald-500/20 outline-none text-sm font-en font-semibold" />
            </div>
          </div>

          <div class="p-3 rounded-2xl bg-emerald-50/80 border border-emerald-200/80 text-xs text-emerald-950 flex flex-wrap items-center justify-between gap-2">
            <span>
              <strong>อิสระเต็มที่:</strong> พิมพ์ประโยคเต็มตามโครงสร้างของนักเรียนเองได้เลย เช่น <code class="font-en font-bold">Ploy walked to the park yesterday.</code> หรือ <code class="font-en font-bold">She cooked noodles with her mom.</code>
            </span>
            <span class="font-en font-semibold text-emerald-800">Past Simple (-ed)</span>
          </div>

          <div class="space-y-3.5" id="interviewQuestionsContainer"></div>
        </div>

        <div class="lg:col-span-5 flex flex-col gap-5">
          <div class="card-elevated rounded-3xl p-5 sm:p-6 space-y-4">
            <div class="flex items-center justify-between gap-2">
              <div>
                <span class="text-xs font-bold text-emerald-700">Partner Short Story • แก้ไขได้เอง</span>
                <h3 class="font-display text-lg sm:text-xl font-bold text-slate-900">เรื่องสั้นจากข้อมูลของเพื่อน</h3>
              </div>
              <button id="copyStoryBtn" type="button"
                class="btn-tactile px-3.5 py-2 rounded-xl bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-bold flex items-center gap-1.5 cursor-pointer">
                <span id="copyStoryIcon">📋</span>
                <span id="copyStoryLabel">Copy Story</span>
              </button>
            </div>

            <textarea id="generatedStoryTextarea" rows="6"
              aria-label="เรื่องสั้นจากข้อมูลของเพื่อนที่สามารถพิมพ์แก้ไขเพิ่มเติมได้"
              class="w-full p-4 rounded-2xl bg-gradient-to-br from-emerald-50/90 via-white to-sky-50/70 border border-emerald-200 focus:border-emerald-500 focus:ring-2 focus:ring-emerald-500/20 outline-none font-en text-sm sm:text-base leading-relaxed text-slate-800"></textarea>

            <div class="flex flex-wrap items-center justify-between gap-2">
              <div class="flex items-center gap-2">
                <button id="speakStoryBtn" type="button"
                  class="btn-tactile px-3.5 py-2 rounded-xl bg-slate-100 hover:bg-slate-200 text-slate-800 text-xs font-bold flex items-center gap-1.5 cursor-pointer">
                  <span>🔊</span>
                  <span>ฟังตัวอย่างการเล่าเรื่องสั้น</span>
                </button>
                <button id="syncStoryFromNotesBtn" type="button"
                  class="px-3 py-2 rounded-xl text-xs font-semibold text-emerald-800 bg-emerald-50 hover:bg-emerald-100 border border-emerald-200 cursor-pointer">
                  รวมประโยคใหม่ ↻
                </button>
              </div>
              <button id="resetInterviewBtn" type="button"
                class="px-3 py-2 rounded-xl text-xs font-semibold text-slate-500 hover:text-slate-800 hover:bg-slate-100 cursor-pointer">
                ล้างคำตอบตัวอย่าง
              </button>
            </div>
          </div>

          <div class="rounded-3xl p-5 bg-slate-900 text-white space-y-3">
            <div class="flex items-center justify-between">
              <h4 class="font-display font-bold text-base text-amber-300">🎤 Speaking Checklist ก่อนเล่าเรื่องสั้น</h4>
              <span id="checklistProgressText" class="text-xs font-bold text-emerald-300">0/4 ข้อ</span>
            </div>
            <p class="text-xs text-slate-300">ติ๊กตรวจสอบความพร้อมก่อนนำเสนอเรื่องสั้นของเพื่อนให้กลุ่มหรือชั้นเรียนฟัง:</p>

            <ul class="space-y-2 text-xs sm:text-sm" id="speakingChecklist">
              <li class="flex items-start gap-2.5">
                <input type="checkbox" class="chk-item mt-1 w-4 h-4 rounded accent-emerald-400 cursor-pointer" />
                <span>ใช้โครงสร้าง <strong class="font-en text-amber-300">Subject + Verb-ed</strong> เล่าเหตุการณ์ในอดีตถูกต้อง</span>
              </li>
              <li class="flex items-start gap-2.5">
                <input type="checkbox" class="chk-item mt-1 w-4 h-4 rounded accent-emerald-400 cursor-pointer" />
                <span>ออกเสียงท้าย <strong class="font-en text-sky-300">-ed</strong> ได้ชัดเจน (<strong class="font-en">/t/</strong>, <strong class="font-en">/d/</strong>, หรือ <strong class="font-en">/ɪd/</strong>)</span>
              </li>
              <li class="flex items-start gap-2.5">
                <input type="checkbox" class="chk-item mt-1 w-4 h-4 rounded accent-emerald-400 cursor-pointer" />
                <span>เชื่อมประโยคต่อเนื่องเป็นเรื่องสั้นที่ฟังเข้าใจง่าย</span>
              </li>
              <li class="flex items-start gap-2.5">
                <input type="checkbox" class="chk-item mt-1 w-4 h-4 rounded accent-emerald-400 cursor-pointer" />
                <span>สบตาและพูดด้วยน้ำเสียงมั่นใจ สื่อสารกับผู้ฟังได้จริง</span>
              </li>
            </ul>
          </div>
        </div>
      </div>
    </section>

  </main>

  <script>
    (() => {
      'use strict';

      // 18 regular verbs categorized by -ed pronunciation (/t/, /d/, /ɪd/)
      const VERB_BANK = [
        { base: 'watch', past: 'watched', sound: '/t/', th: 'ดู / ชม', frame: 'I watched a funny movie yesterday.', rule: 'ลงท้ายด้วยเสียงไม่ก้อง /tʃ/ (ch) จึงออกเสียงท้ายเป็น /t/' },
        { base: 'walk', past: 'walked', sound: '/t/', th: 'เดิน', frame: 'I walked to school this morning.', rule: 'ลงท้ายด้วยเสียงไม่ก้อง /k/ จึงออกเสียงท้ายเป็น /t/' },
        { base: 'jump', past: 'jumped', sound: '/t/', th: 'กระโดด', frame: 'I jumped high during P.E. class.', rule: 'ลงท้ายด้วยเสียงไม่ก้อง /p/ จึงออกเสียงท้ายเป็น /t/' },
        { base: 'help', past: 'helped', sound: '/t/', th: 'ช่วยเหลือ', frame: 'I helped my mom with chores yesterday.', rule: 'ลงท้ายด้วยเสียงไม่ก้อง /p/ จึงออกเสียงท้ายเป็น /t/' },
        { base: 'cook', past: 'cooked', sound: '/t/', th: 'ทำอาหาร', frame: 'I cooked fried rice last weekend.', rule: 'ลงท้ายด้วยเสียงไม่ก้อง /k/ จึงออกเสียงท้ายเป็น /t/' },
        { base: 'dance', past: 'danced', sound: '/t/', th: 'เต้นรำ', frame: 'I danced to pop music at home.', rule: 'ลงท้ายด้วยเสียงไม่ก้อง /s/ จึงออกเสียงท้ายเป็น /t/' },

        { base: 'play', past: 'played', sound: '/d/', th: 'เล่น', frame: 'I played badminton after school yesterday.', rule: 'ลงท้ายด้วยเสียงก้อง (สระ /eɪ/) จึงออกเสียงท้ายเป็น /d/' },
        { base: 'clean', past: 'cleaned', sound: '/d/', th: 'ทำความสะอาด', frame: 'I cleaned my bedroom last Sunday.', rule: 'ลงท้ายด้วยเสียงก้อง /n/ จึงออกเสียงท้ายเป็น /d/' },
        { base: 'study', past: 'studied', sound: '/d/', th: 'เรียน / ทบทวน', frame: 'I studied English vocabulary last night.', rule: 'เปลี่ยน y เป็น i แล้วเติม -ed ลงท้ายด้วยเสียงก้อง จึงออกเสียง /d/' },
        { base: 'listen', past: 'listened', sound: '/d/', th: 'ฟัง', frame: 'I listened to music on the bus.', rule: 'ลงท้ายด้วยเสียงก้อง /n/ จึงออกเสียงท้ายเป็น /d/' },
        { base: 'call', past: 'called', sound: '/d/', th: 'โทรหา / เรียก', frame: 'I called my best friend yesterday evening.', rule: 'ลงท้ายด้วยเสียงก้อง /l/ จึงออกเสียงท้ายเป็น /d/' },
        { base: 'open', past: 'opened', sound: '/d/', th: 'เปิด', frame: 'I opened the window in the morning.', rule: 'ลงท้ายด้วยเสียงก้อง /n/ จึงออกเสียงท้ายเป็น /d/' },

        { base: 'visit', past: 'visited', sound: '/ɪd/', th: 'เยี่ยมเยียน / ไปเที่ยว', frame: 'I visited my grandparents last month.', rule: 'คำเดิมลงท้ายด้วยเสียง /t/ จึงออกเสียงเพิ่มพยางค์เป็น /ɪd/' },
        { base: 'start', past: 'started', sound: '/ɪd/', th: 'เริ่มต้น', frame: 'I started my homework at 7 p.m.', rule: 'คำเดิมลงท้ายด้วยเสียง /t/ จึงออกเสียงเพิ่มพยางค์เป็น /ɪd/' },
        { base: 'want', past: 'wanted', sound: '/ɪd/', th: 'ต้องการ / อยากได้', frame: 'I wanted a cup of iced tea yesterday.', rule: 'คำเดิมลงท้ายด้วยเสียง /t/ จึงออกเสียงเพิ่มพยางค์เป็น /ɪd/' },
        { base: 'need', past: 'needed', sound: '/ɪd/', th: 'ต้องการ / จำเป็นต้องใช้', frame: 'I needed a new pen for class.', rule: 'คำเดิมลงท้ายด้วยเสียง /d/ จึงออกเสียงเพิ่มพยางค์เป็น /ɪd/' },
        { base: 'paint', past: 'painted', sound: '/ɪd/', th: 'ระบายสี / วาดภาพ', frame: 'I painted a picture in art class.', rule: 'คำเดิมลงท้ายด้วยเสียง /t/ จึงออกเสียงเพิ่มพยางค์เป็น /ɪd/' },
        { base: 'invite', past: 'invited', sound: '/ɪd/', th: 'เชิญ / ชวน', frame: 'I invited my friend to lunch.', rule: 'คำเดิมลงท้ายด้วยเสียง /t/ จึงออกเสียงเพิ่มพยางค์เป็น /ɪd/' }
      ];

      // Model sentences for Stage 2 repetition practice
      const MODEL_SENTENCES = [
        {
          subject: 'We',
          verbEd: 'cleaned',
          sound: '/d/',
          detail: 'our classroom yesterday',
          th: 'คำแปล: พวกเราทำความสะอาดห้องเรียนเมื่อวานนี้'
        },
        {
          subject: 'She',
          verbEd: 'visited',
          sound: '/ɪd/',
          detail: 'the science museum last weekend',
          th: 'คำแปล: เธอไปเยี่ยมชมพิพิธภัณฑ์วิทยาศาสตร์เมื่อสุดสัปดาห์ที่แล้ว'
        },
        {
          subject: 'They',
          verbEd: 'watched',
          sound: '/t/',
          detail: 'a football match last night',
          th: 'คำแปล: พวกเขาดูการแข่งขันฟุตบอลเมื่อคืนนี้'
        },
        {
          subject: 'I',
          verbEd: 'studied',
          sound: '/d/',
          detail: 'for the M.4 quiz yesterday evening',
          th: 'คำแปล: ฉันทบทวนบทเรียนสำหรับควิซ ม.4 เมื่อเย็นวานนี้'
        }
      ];

      // Interview prompts for Stage 3 free sentence construction
      const INTERVIEW_QUESTIONS = [
        {
          id: 'q1',
          promptEn: 'What did you do yesterday afternoon?',
          promptTh: 'เมื่อบ่ายวานนี้เธอทำอะไร?',
          defaultSentence: 'Ploy played badminton with classmates yesterday afternoon.',
          structureHint: 'โครงสร้าง: Subject + Verb-ed + Object/Time',
          chips: [
            'Ploy played badminton after school.',
            'She walked in the park yesterday.'
          ]
        },
        {
          id: 'q2',
          promptEn: 'Did you help at home or study last night?',
          promptTh: 'เมื่อคืนนี้เธอช่วยงานบ้านหรือทบทวนบทเรียนไหม?',
          defaultSentence: 'She helped her mom at home last night.',
          structureHint: 'โครงสร้าง: Subject + Verb-ed + Place/Time',
          chips: [
            'She studied English vocabulary last night.',
            'Ploy cleaned her bedroom before bed.'
          ]
        },
        {
          id: 'q3',
          promptEn: 'Where did you visit or walk recently?',
          promptTh: 'ช่วงนี้เธอไปเที่ยวหรือเดินเล่นที่ไหนมาบ้าง?',
          defaultSentence: 'She visited the night market with her family.',
          structureHint: 'โครงสร้าง: Subject + Verb-ed + Place + Partner',
          chips: [
            'She visited her grandparents last week.',
            'Ploy walked near the river recently.'
          ]
        },
        {
          id: 'q4',
          promptEn: 'What did you cook, play, or watch last weekend?',
          promptTh: 'สุดสัปดาห์ที่ผ่านมาเธอทำอาหาร เล่น หรือดูอะไร?',
          defaultSentence: 'Finally, she cooked fried rice last weekend.',
          structureHint: 'โครงสร้าง: Connector + Subject + Verb-ed + ...',
          chips: [
            'Finally, she watched a comedy movie.',
            'Over the weekend, she painted a picture.'
          ]
        }
      ];

      const appState = {
        activeStage: 1,
        soundFilter: 'all',
        currentVerb: VERB_BANK[0],
        savedSentences: [],
        modelIndex: 0,
        drillIndex: 0,
        drillOrder: [],
        drillCorrect: 0,
        drillAnsweredCount: 0,
        drillAnsweredCurrent: false,
        clockSeconds: 0,
        clockRunning: false,
        clockInterval: null,
        interviewStructures: {}
      };

      INTERVIEW_QUESTIONS.forEach((q) => {
        appState.interviewStructures[q.id] = q.defaultSentence;
      });

      // =========================================================
      // STOPWATCH CLOCK LOGIC
      // =========================================================
      const timerDisplay = document.getElementById('timerDisplay');
      const timerStageLabel = document.getElementById('timerStageLabel');
      const timerStartPauseBtn = document.getElementById('timerStartPauseBtn');
      const timerResetBtn = document.getElementById('timerResetBtn');

      function renderTimer() {
        const mins = Math.floor(appState.clockSeconds / 60);
        const secs = appState.clockSeconds % 60;
        timerDisplay.textContent = `${String(mins).padStart(2, '0')}:${String(secs).padStart(2, '0')}`;
        timerStartPauseBtn.textContent = appState.clockRunning ? 'หยุด' : 'เริ่ม';
        timerStageLabel.textContent = appState.clockRunning ? 'กำลังเดินเวลา' : 'ไม่จำกัดเวลา';
      }

      function startTimer() {
        if (appState.clockRunning) return;
        appState.clockRunning = true;
        renderTimer();
        appState.clockInterval = setInterval(() => {
          appState.clockSeconds += 1;
          renderTimer();
        }, 1000);
      }

      function stopTimer() {
        appState.clockRunning = false;
        if (appState.clockInterval) {
          clearInterval(appState.clockInterval);
          appState.clockInterval = null;
        }
        renderTimer();
      }

      timerStartPauseBtn.addEventListener('click', () => {
        if (appState.clockRunning) stopTimer();
        else startTimer();
      });

      timerResetBtn.addEventListener('click', () => {
        stopTimer();
        appState.clockSeconds = 0;
        renderTimer();
      });

      // =========================================================
      // SPEECH SYNTHESIS & STAGE NAVIGATION
      // =========================================================
      const speechStatusNote = document.getElementById('speechStatusNote');

      function speakEnglish(text) {
        const cleanText = String(text || '').trim();
        if (!cleanText) return;

        try {
          if ('speechSynthesis' in window) {
            window.speechSynthesis.cancel();
            const utterance = new SpeechSynthesisUtterance(cleanText);
            utterance.lang = 'en-US';
            utterance.rate = 0.92;
            utterance.onstart = () => {
              if (speechStatusNote) speechStatusNote.textContent = `กำลังออกเสียง: "${cleanText}"`;
            };
            utterance.onend = () => {
              if (speechStatusNote) speechStatusNote.textContent = 'ออกเสียงพร้อมกันดังๆ';
            };
            utterance.onerror = () => {
              if (speechStatusNote) speechStatusNote.textContent = 'ออกเสียงตามครูหรือเพื่อนได้เลย';
            };
            window.speechSynthesis.speak(utterance);
          } else if (speechStatusNote) {
            speechStatusNote.textContent = 'เบราว์เซอร์ไม่รองรับเสียงสังเคราะห์ — ออกเสียงตามได้เลย';
          }
        } catch (err) {
          if (speechStatusNote) speechStatusNote.textContent = 'ออกเสียงตามได้เลย';
        }
      }

      const stageTabs = Array.from(document.querySelectorAll('.stage-tab'));
      const stagePanels = {
        1: document.getElementById('stage1Panel'),
        2: document.getElementById('stage2Panel'),
        3: document.getElementById('stage3Panel')
      };

      function switchStage(stageNum) {
        const targetStage = [1, 2, 3].includes(Number(stageNum)) ? Number(stageNum) : 1;
        appState.activeStage = targetStage;

        stageTabs.forEach((tab) => {
          const isCurrent = Number(tab.dataset.stage) === targetStage;
          tab.classList.toggle('border-amber-400', isCurrent && targetStage === 1);
          tab.classList.toggle('ring-2', isCurrent);
          tab.classList.toggle('ring-amber-400/25', isCurrent && targetStage === 1);
          tab.classList.toggle('border-sky-400', isCurrent && targetStage === 2);
          tab.classList.toggle('ring-sky-400/25', isCurrent && targetStage === 2);
          tab.classList.toggle('border-emerald-400', isCurrent && targetStage === 3);
          tab.classList.toggle('ring-emerald-400/25', isCurrent && targetStage === 3);
          tab.classList.toggle('shadow-sm', isCurrent);
          tab.classList.toggle('bg-white', isCurrent);
          tab.classList.toggle('bg-white/80', !isCurrent);
          tab.classList.toggle('border-slate-200', !isCurrent);
        });

        Object.entries(stagePanels).forEach(([num, panel]) => {
          if (!panel) return;
          if (Number(num) === targetStage) {
            panel.classList.remove('hidden');
          } else {
            panel.classList.add('hidden');
          }
        });
      }

      stageTabs.forEach((tab) => {
        tab.addEventListener('click', () => {
          switchStage(tab.dataset.stage);
        });
      });

      document.getElementById('goStage2From1Btn').addEventListener('click', () => switchStage(2));
      document.getElementById('goStage3From2Btn').addEventListener('click', () => switchStage(3));

      // =========================================================
      // STAGE 1: VERB SPINNER & PERSONAL SENTENCE BUILDER
      // =========================================================
      const cardSoundBadge = document.getElementById('cardSoundBadge');
      const cardThaiMeaning = document.getElementById('cardThaiMeaning');
      const cardBaseVerb = document.getElementById('cardBaseVerb');
      const cardPastVerb = document.getElementById('cardPastVerb');
      const cardSoundRuleHint = document.getElementById('cardSoundRuleHint');
      const cardSentenceFrame = document.getElementById('cardSentenceFrame');
      const verbChipBank = document.getElementById('verbChipBank');
      const builderVerbPill = document.getElementById('builderVerbPill');
      const personalDetailInput = document.getElementById('personalDetailInput');
      const completedPersonalSentence = document.getElementById('completedPersonalSentence');
      const savedSentencesContainer = document.getElementById('savedSentencesContainer');
      const swapPromptBaseVerb = document.getElementById('swapPromptBaseVerb');
      const verbSpinnerCard = document.getElementById('verbSpinnerCard');

      function getFilteredVerbs() {
        if (appState.soundFilter === 'all') return VERB_BANK;
        return VERB_BANK.filter((v) => v.sound === appState.soundFilter);
      }

      function renderVerbChipBank() {
        const list = getFilteredVerbs();
        verbChipBank.innerHTML = list.map((v) => {
          const active = v.past === appState.currentVerb.past;
          return `<button type="button" data-past="${escapeAttr(v.past)}"
            class="verb-chip px-2.5 py-1 rounded-xl text-xs font-en font-bold border transition cursor-pointer ${
              active
                ? 'bg-slate-900 text-amber-300 border-slate-900 shadow-xs'
                : 'bg-slate-50 hover:bg-amber-50 text-slate-700 border-slate-200'
            }">
            ${escapeHtml(v.past)} <span class="opacity-70">(${escapeHtml(v.sound)})</span>
          </button>`;
        }).join('');

        verbChipBank.querySelectorAll('.verb-chip').forEach((chip) => {
          chip.addEventListener('click', () => {
            const found = VERB_BANK.find((item) => item.past === chip.dataset.past);
            if (found) selectVerb(found, true);
          });
        });
      }

      function updatePersonalSentencePreview() {
        const verbPast = appState.currentVerb.past;
        const detail = (personalDetailInput.value || '').trim();
        if (detail) {
          const cleanDetail = /[.!?]$/.test(detail) ? detail : `${detail}.`;
          completedPersonalSentence.textContent = `I ${verbPast} ${cleanDetail}`;
        } else {
          completedPersonalSentence.textContent = appState.currentVerb.frame.replace(
            new RegExp(`\\b${verbPast}\\b`, 'i'),
            verbPast
          );
        }
      }

      function selectVerb(verbObj, animateCard = true) {
        if (!verbObj) return;
        appState.currentVerb = verbObj;

        cardSoundBadge.textContent = verbObj.sound;
        cardThaiMeaning.textContent = verbObj.th;
        cardBaseVerb.textContent = verbObj.base;
        cardPastVerb.textContent = verbObj.past;
        cardSoundRuleHint.innerHTML = `${escapeHtml(verbObj.rule)}`;
        cardSentenceFrame.innerHTML = `I <span class="text-amber-300 underline decoration-amber-400/60 decoration-2 underline-offset-4">${escapeHtml(verbObj.past)}</span> ${escapeHtml(
          verbObj.frame.replace(new RegExp(`^I\\s+${verbObj.past}\\s+`, 'i'), '')
        )}`;

        builderVerbPill.textContent = `${verbObj.past} (${verbObj.sound})`;
        swapPromptBaseVerb.textContent = verbObj.base;

        if (animateCard && verbSpinnerCard) {
          verbSpinnerCard.classList.remove('animate-pop');
          void verbSpinnerCard.offsetWidth;
          verbSpinnerCard.classList.add('animate-pop');
        }

        renderVerbChipBank();
        updatePersonalSentencePreview();
      }

      function drawRandomVerb() {
        const pool = getFilteredVerbs();
        if (!pool.length) return;
        const candidates = pool.length > 1
          ? pool.filter((item) => item.past !== appState.currentVerb.past)
          : pool;
        const pick = candidates[Math.floor(Math.random() * candidates.length)];
        selectVerb(pick, true);
      }

      document.querySelectorAll('.sound-filter-btn').forEach((btn) => {
        btn.addEventListener('click', () => {
          appState.soundFilter = btn.dataset.filter || 'all';
          document.querySelectorAll('.sound-filter-btn').forEach((b) => {
            const isSel = b.dataset.filter === appState.soundFilter;
            b.classList.toggle('bg-slate-900', isSel);
            b.classList.toggle('text-white', isSel);
          });
          const pool = getFilteredVerbs();
          if (pool.length && !pool.some((v) => v.past === appState.currentVerb.past)) {
            selectVerb(pool[0], true);
          } else {
            renderVerbChipBank();
          }
        });
      });

      document.getElementById('drawVerbBtn').addEventListener('click', drawRandomVerb);
      document.getElementById('speakVerbBtn').addEventListener('click', () => {
        speakEnglish(`${appState.currentVerb.past}. ${completedPersonalSentence.textContent}`);
      });

      personalDetailInput.addEventListener('input', updatePersonalSentencePreview);
      document.querySelectorAll('.detail-chip').forEach((chip) => {
        chip.addEventListener('click', () => {
          const snippet = chip.dataset.snippet || '';
          const current = personalDetailInput.value.trim();
          personalDetailInput.value = current ? `${current} ${snippet}`.replace(/\s+/g, ' ') : snippet;
          updatePersonalSentencePreview();
        });
      });

      document.getElementById('speakPersonalBtn').addEventListener('click', () => {
        speakEnglish(completedPersonalSentence.textContent);
      });

      function renderSavedSentences() {
        if (!appState.savedSentences.length) {
          savedSentencesContainer.innerHTML = '<p class="text-xs text-slate-400 italic">ยังไม่มีประโยคที่บันทึก กด “บันทึกประโยคนี้” เพื่อเก็บไว้แลกเปลี่ยนกับเพื่อน</p>';
          return;
        }
        savedSentencesContainer.innerHTML = appState.savedSentences.map((item, idx) => `
          <div class="flex items-center justify-between gap-2 px-3 py-2 rounded-xl bg-slate-50 border border-slate-200 text-xs">
            <div class="min-w-0">
              <span class="font-en font-bold text-slate-900">${escapeHtml(item.sentence)}</span>
              <span class="ml-1.5 font-en font-bold text-amber-700">${escapeHtml(item.sound)}</span>
            </div>
            <button type="button" data-idx="${idx}" class="remove-saved-btn text-slate-400 hover:text-rose-600 font-bold px-1.5 cursor-pointer" title="ลบ">✕</button>
          </div>
        `).join('');

        savedSentencesContainer.querySelectorAll('.remove-saved-btn').forEach((btn) => {
          btn.addEventListener('click', () => {
            const idx = Number(btn.dataset.idx);
            appState.savedSentences.splice(idx, 1);
            renderSavedSentences();
          });
        });
      }

      document.getElementById('saveSentenceToListBtn').addEventListener('click', () => {
        const sentenceText = completedPersonalSentence.textContent.trim();
        if (!sentenceText) return;
        appState.savedSentences.unshift({
          sentence: sentenceText,
          sound: appState.currentVerb.sound
        });
        if (appState.savedSentences.length > 6) appState.savedSentences.pop();
        renderSavedSentences();
      });

      // =========================================================
      // STAGE 2: MODEL SENTENCE, CUSTOMIZER & /t/ /d/ /ɪd/ QUIZ
      // =========================================================
      const modelSubject = document.getElementById('modelSubject');
      const modelVerbEd = document.getElementById('modelVerbEd');
      const modelSoundTag = document.getElementById('modelSoundTag');
      const modelDetail = document.getElementById('modelDetail');
      const modelThaiTrans = document.getElementById('modelThaiTrans');
      const customSubSelect = document.getElementById('customSubSelect');
      const customVerbSelect = document.getElementById('customVerbSelect');
      const customDetailInput = document.getElementById('customDetailInput');
      const customAdaptedPreview = document.getElementById('customAdaptedPreview');

      function renderModelSentence() {
        const m = MODEL_SENTENCES[appState.modelIndex % MODEL_SENTENCES.length];
        modelSubject.textContent = m.subject;
        modelVerbEd.textContent = m.verbEd;
        modelSoundTag.textContent = `(${m.sound})`;
        modelDetail.textContent = m.detail;
        modelThaiTrans.textContent = m.th;
      }

      document.getElementById('nextModelBtn').addEventListener('click', () => {
        appState.modelIndex = (appState.modelIndex + 1) % MODEL_SENTENCES.length;
        renderModelSentence();
      });

      document.getElementById('speakModelBtn').addEventListener('click', () => {
        const m = MODEL_SENTENCES[appState.modelIndex % MODEL_SENTENCES.length];
        speakEnglish(`${m.subject} ${m.verbEd} ${m.detail}.`);
      });

      function populateCustomVerbSelect() {
        customVerbSelect.innerHTML = VERB_BANK.map(
          (v) => `<option value="${escapeAttr(v.past)}">${escapeHtml(v.past)} (${escapeHtml(v.sound)}) — ${escapeHtml(v.th)}</option>`
        ).join('');
        customVerbSelect.value = 'cleaned';
      }

      function updateCustomAdaptedPreview() {
        const sub = customSubSelect.value || 'I';
        const verb = customVerbSelect.value || 'cleaned';
        const detail = (customDetailInput.value || 'my room last night').trim();
        const cleanDetail = /[.!?]$/.test(detail) ? detail : `${detail}.`;
        customAdaptedPreview.textContent = `${sub} ${verb} ${cleanDetail}`;
      }

      customSubSelect.addEventListener('change', updateCustomAdaptedPreview);
      customVerbSelect.addEventListener('change', updateCustomAdaptedPreview);
      customDetailInput.addEventListener('input', updateCustomAdaptedPreview);
      document.getElementById('speakCustomBtn').addEventListener('click', () => {
        speakEnglish(customAdaptedPreview.textContent);
      });

      const drillScoreDisplay = document.getElementById('drillScoreDisplay');
      const drillBaseWord = document.getElementById('drillBaseWord');
      const drillEdWord = document.getElementById('drillEdWord');
      const drillFeedbackBox = document.getElementById('drillFeedbackBox');
      const drillFeedbackText = document.getElementById('drillFeedbackText');
      const nextDrillBtn = document.getElementById('nextDrillBtn');

      function shuffleIndices(len) {
        const arr = Array.from({ length: len }, (_, i) => i);
        for (let i = arr.length - 1; i > 0; i--) {
          const j = Math.floor(Math.random() * (i + 1));
          [arr[i], arr[j]] = [arr[j], arr[i]];
        }
        return arr;
      }

      function getCurrentDrillVerb() {
        if (!appState.drillOrder.length) {
          appState.drillOrder = shuffleIndices(VERB_BANK.length);
        }
        const idx = appState.drillOrder[appState.drillIndex % appState.drillOrder.length];
        return VERB_BANK[idx];
      }

      function renderDrillQuestion() {
        const item = getCurrentDrillVerb();
        appState.drillAnsweredCurrent = false;
        drillBaseWord.textContent = item.base;
        drillEdWord.textContent = item.past;
        drillScoreDisplay.textContent = `${appState.drillCorrect} / ${appState.drillAnsweredCount}`;
        drillFeedbackBox.className = 'min-h-[68px] p-3.5 rounded-2xl bg-slate-100 border border-slate-200 text-xs sm:text-sm text-slate-700 flex items-center justify-between gap-2';
        drillFeedbackText.textContent = 'เลือกเสียง /t/, /d/ หรือ /ɪd/ เพื่อตรวจสอบความเข้าใจ';
        nextDrillBtn.classList.add('hidden');
      }

      document.querySelectorAll('.drill-choice-btn').forEach((btn) => {
        btn.addEventListener('click', () => {
          if (appState.drillAnsweredCurrent) return;
          appState.drillAnsweredCurrent = true;
          appState.drillAnsweredCount += 1;

          const chosen = btn.dataset.answer;
          const item = getCurrentDrillVerb();
          const isCorrect = chosen === item.sound;

          if (isCorrect) {
            appState.drillCorrect += 1;
            drillFeedbackBox.className = 'min-h-[68px] p-3.5 rounded-2xl bg-emerald-50 border border-emerald-300 text-xs sm:text-sm text-emerald-950 flex items-center justify-between gap-2 animate-pop';
            drillFeedbackText.innerHTML = `<strong>ถูกต้อง!</strong> <span class="font-en font-bold">${escapeHtml(item.past)}</span> ออกเสียง <span class="font-en font-bold">${escapeHtml(item.sound)}</span> — ${escapeHtml(item.rule)}`;
          } else {
            drillFeedbackBox.className = 'min-h-[68px] p-3.5 rounded-2xl bg-rose-50 border border-rose-300 text-xs sm:text-sm text-rose-950 flex items-center justify-between gap-2 animate-shake';
            drillFeedbackText.innerHTML = `<strong>ยังไม่ตรง (${escapeHtml(chosen)})</strong> คำตอบที่ถูกคือ <span class="font-en font-bold">${escapeHtml(item.sound)}</span> — ${escapeHtml(item.rule)}`;
          }

          drillScoreDisplay.textContent = `${appState.drillCorrect} / ${appState.drillAnsweredCount}`;
          nextDrillBtn.classList.remove('hidden');
        });
      });

      nextDrillBtn.addEventListener('click', () => {
        appState.drillIndex += 1;
        if (appState.drillIndex % VERB_BANK.length === 0) {
          appState.drillOrder = shuffleIndices(VERB_BANK.length);
        }
        renderDrillQuestion();
      });

      document.getElementById('speakDrillWordBtn').addEventListener('click', () => {
        const item = getCurrentDrillVerb();
        speakEnglish(item.past);
      });

      // =========================================================
      // STAGE 3: PARTNER INTERVIEW, SHORT STORY & CHECKLIST
      // =========================================================
      const partnerNameInput = document.getElementById('partnerNameInput');
      const interviewQuestionsContainer = document.getElementById('interviewQuestionsContainer');
      const generatedStoryTextarea = document.getElementById('generatedStoryTextarea');
      const copyStoryBtn = document.getElementById('copyStoryBtn');
      const copyStoryLabel = document.getElementById('copyStoryLabel');

      let storyManuallyEdited = false;

      // Detect -ed ending pronunciation sound (/t/, /d/, or /ɪd/) from learner sentences
      function detectSentenceEdSound(sentenceText) {
        const raw = String(sentenceText || '').trim();
        if (!raw) {
          return {
            tag: 'พิมพ์โครงสร้างเอง',
            badgeClass: 'bg-slate-200 text-slate-700',
            hint: 'พิมพ์โครงสร้างประโยค Past Simple ได้เลย เช่น Ploy walked to school yesterday.'
          };
        }

        const words = raw.toLowerCase().match(/[a-z']+/g) || [];
        const edWords = words.filter((w) => w.endsWith('ed') && w.length > 2);

        if (edWords.length === 0) {
          return {
            tag: 'โครงสร้างอิสระ',
            badgeClass: 'bg-amber-100 text-amber-900',
            hint: 'ยังไม่พบคำลงท้าย -ed ในประโยค — ลองใช้ Regular Verb เช่น played, walked, visited, cooked'
          };
        }

        const targetWord = edWords[0];
        const stem = targetWord.slice(0, -2);
        const lastChar = stem.slice(-1);
        const lastTwo = stem.slice(-2);

        if (
          lastChar === 't' ||
          lastChar === 'd' ||
          lastTwo === 'te' ||
          lastTwo === 'de'
        ) {
          return {
            tag: `${targetWord} → /ɪd/`,
            badgeClass: 'bg-emerald-100 text-emerald-900',
            hint: `พบ "${targetWord}" (ลงท้ายเสียง /t/ หรือ /d/) → ออกเสียงท้ายเป็น /ɪd/`
          };
        }

        const voicelessEndings = ['p', 'k', 'f', 's', 'x', 'ch', 'sh', 'gh'];
        if (voicelessEndings.some((suf) => stem.endsWith(suf))) {
          return {
            tag: `${targetWord} → /t/`,
            badgeClass: 'bg-rose-100 text-rose-800',
            hint: `พบ "${targetWord}" (เสียงลงท้ายไม่ก้อง) → ออกเสียงท้ายเป็น /t/`
          };
        }

        return {
          tag: `${targetWord} → /d/`,
          badgeClass: 'bg-sky-100 text-sky-900',
          hint: `พบ "${targetWord}" (เสียงลงท้ายก้อง) → ออกเสียงท้ายเป็น /d/`
        };
      }

      function renderInterviewCards() {
        interviewQuestionsContainer.innerHTML = INTERVIEW_QUESTIONS.map((q, idx) => {
          const sentenceVal = appState.interviewStructures[q.id] || '';
          const soundInfo = detectSentenceEdSound(sentenceVal);

          const chipHtml = q.chips
            .map((c) => `<button type="button" data-qid="${q.id}" data-sentence="${escapeAttr(c)}"
              class="q-snippet-btn px-2.5 py-1 rounded-lg text-[11px] font-en bg-slate-100 hover:bg-emerald-100 text-slate-700 hover:text-emerald-950 font-medium cursor-pointer">
              + ${escapeHtml(c)}
            </button>`)
            .join('');

          return `
            <div class="p-3.5 sm:p-4 rounded-2xl bg-slate-50/90 border border-slate-200 space-y-2.5">
              <div class="flex items-start justify-between gap-2">
                <div>
                  <span class="text-[11px] font-bold text-emerald-700">คำถามที่ ${idx + 1}</span>
                  <div class="font-en text-sm sm:text-base font-bold text-slate-900">“${escapeHtml(q.promptEn)}”</div>
                  <div class="text-xs text-slate-600">${escapeHtml(q.promptTh)}</div>
                </div>
                <span data-qid="${q.id}" class="q-sound-badge font-en text-[11px] font-extrabold px-2.5 py-1 rounded-full shrink-0 ${soundInfo.badgeClass}">
                  ${escapeHtml(soundInfo.tag)}
                </span>
              </div>

              <div>
                <div class="text-[11px] font-semibold text-slate-500 mb-1">${escapeHtml(q.structureHint)}</div>
                <textarea rows="2" data-qid="${q.id}"
                  placeholder="พิมพ์โครงสร้างประโยคของคุณเอง..."
                  aria-label="พิมพ์โครงสร้างประโยคสำหรับคำถามที่ ${idx + 1}"
                  class="q-structure-input w-full px-3.5 py-2 rounded-xl border border-slate-300 focus:border-emerald-500 focus:ring-2 focus:ring-emerald-500/20 outline-none bg-white text-xs sm:text-sm font-en font-semibold text-slate-900 leading-relaxed">${escapeHtml(sentenceVal)}</textarea>
              </div>

              <div class="flex flex-wrap items-center justify-between gap-2">
                <p data-qid="${q.id}" class="q-sound-hint text-[11px] text-slate-500">${escapeHtml(soundInfo.hint)}</p>
                <div class="flex flex-wrap gap-1.5">${chipHtml}</div>
              </div>
            </div>
          `;
        }).join('');

        interviewQuestionsContainer.querySelectorAll('.q-structure-input').forEach((inp) => {
          inp.addEventListener('input', () => {
            const qid = inp.dataset.qid;
            appState.interviewStructures[qid] = inp.value;

            const info = detectSentenceEdSound(inp.value);
            const badge = interviewQuestionsContainer.querySelector(`.q-sound-badge[data-qid="${qid}"]`);
            const hint = interviewQuestionsContainer.querySelector(`.q-sound-hint[data-qid="${qid}"]`);
            if (badge) {
              badge.className = `q-sound-badge font-en text-[11px] font-extrabold px-2.5 py-1 rounded-full shrink-0 ${info.badgeClass}`;
              badge.textContent = info.tag;
            }
            if (hint) {
              hint.textContent = info.hint;
            }

            if (!storyManuallyEdited) {
              renderShortStory(true);
            }
          });
        });

        interviewQuestionsContainer.querySelectorAll('.q-snippet-btn').forEach((btn) => {
          btn.addEventListener('click', () => {
            const qid = btn.dataset.qid;
            const sent = btn.dataset.sentence || '';
            appState.interviewStructures[qid] = sent;
            storyManuallyEdited = false;
            renderInterviewCards();
            renderShortStory(true);
          });
        });
      }

      function normalizeSentencePunctuation(text) {
        const trimmed = String(text || '').trim();
        if (!trimmed) return '';
        if (/[.!?]$/.test(trimmed)) return trimmed;
        return `${trimmed}.`;
      }

      function buildStoryText() {
        const name = (partnerNameInput.value || 'My partner').trim();
        const lines = INTERVIEW_QUESTIONS.map((q, idx) => {
          const raw = (appState.interviewStructures[q.id] || '').trim();
          if (!raw) {
            return idx === 0
              ? `${name} shared a past story.`
              : '';
          }
          return normalizeSentencePunctuation(raw);
        }).filter(Boolean);

        return lines.join(' ');
      }

      function renderShortStory(forceUpdate = false) {
        if (forceUpdate || !storyManuallyEdited) {
          generatedStoryTextarea.value = buildStoryText();
          storyManuallyEdited = false;
        }
      }

      generatedStoryTextarea.addEventListener('input', () => {
        storyManuallyEdited = true;
      });

      document.getElementById('syncStoryFromNotesBtn').addEventListener('click', () => {
        storyManuallyEdited = false;
        renderShortStory(true);
      });

      partnerNameInput.addEventListener('input', () => {
        if (!storyManuallyEdited) {
          renderShortStory(true);
        }
      });

      copyStoryBtn.addEventListener('click', () => {
        const text = generatedStoryTextarea.value.trim() || buildStoryText();
        let copied = false;

        try {
          const ta = document.createElement('textarea');
          ta.value = text;
          ta.setAttribute('readonly', '');
          ta.style.position = 'fixed';
          ta.style.left = '-9999px';
          document.body.appendChild(ta);
          ta.select();
          copied = document.execCommand('copy');
          document.body.removeChild(ta);
        } catch (err) {
          copied = false;
        }

        if (!copied && navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(text).catch(() => {});
        }

        copyStoryLabel.textContent = 'Copied!';
        setTimeout(() => {
          copyStoryLabel.textContent = 'Copy Story';
        }, 1600);
      });

      document.getElementById('speakStoryBtn').addEventListener('click', () => {
        speakEnglish(generatedStoryTextarea.value.trim() || buildStoryText());
      });

      document.getElementById('resetInterviewBtn').addEventListener('click', () => {
        INTERVIEW_QUESTIONS.forEach((q) => {
          appState.interviewStructures[q.id] = q.defaultSentence;
        });
        storyManuallyEdited = false;
        renderInterviewCards();
        renderShortStory(true);
      });

      const checklistBoxes = Array.from(document.querySelectorAll('#speakingChecklist .chk-item'));
      const checklistProgressText = document.getElementById('checklistProgressText');

      function updateChecklistProgress() {
        const checked = checklistBoxes.filter((c) => c.checked).length;
        checklistProgressText.textContent = `${checked}/${checklistBoxes.length} ข้อ`;
      }

      checklistBoxes.forEach((box) => {
        box.addEventListener('change', updateChecklistProgress);
      });

      // =========================================================
      // UTILITIES & KEYBOARD SHORTCUTS
      // =========================================================
      function escapeHtml(str) {
        return String(str)
          .replace(/&/g, '&amp;')
          .replace(/</g, '&lt;')
          .replace(/>/g, '&gt;')
          .replace(/"/g, '&quot;');
      }

      function escapeAttr(str) {
        return String(str)
          .replace(/&/g, '&amp;')
          .replace(/"/g, '&quot;')
          .replace(/</g, '&lt;')
          .replace(/>/g, '&gt;');
      }

      document.addEventListener('keydown', (e) => {
        const activeTag = document.activeElement ? document.activeElement.tagName.toLowerCase() : '';
        const isTyping = activeTag === 'input' || activeTag === 'textarea' || activeTag === 'select';

        if (isTyping) return;

        if (e.key === '1') switchStage(1);
        else if (e.key === '2') switchStage(2);
        else if (e.key === '3') switchStage(3);
        else if ((e.key === 'r' || e.key === 'R' || e.key === 'พ') && appState.activeStage === 1) {
          drawRandomVerb();
        } else if (e.code === 'Space') {
          e.preventDefault();
          if (appState.clockRunning) stopTimer();
          else startTimer();
        }
      });

      // Initialize application state
      renderTimer();
      switchStage(1);
      selectVerb(VERB_BANK[0], false);
      renderSavedSentences();
      renderModelSentence();
      populateCustomVerbSelect();
      updateCustomAdaptedPreview();
      appState.drillOrder = shuffleIndices(VERB_BANK.length);
      renderDrillQuestion();
      renderInterviewCards();
      renderShortStory();
      updateChecklistProgress();
    })();
  </script>
</body>
</html>"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_content.strip())

print("Saved index.html successfully")