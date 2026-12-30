/* The reviewer form (/review): keeps a draft on this device, makes a PDF of the finished review in the browser,
   and sends it to /api/review, which emails it to Andrew Lee. If sending fails, the reviewer still gets the PDF. */
(function () {
  'use strict';
  var form = document.getElementById('reviewForm');
  var DRAFT = 'osn-review-draft', MAIL = 'andrew@opensourcenursing.ca', MAX_FIXES = 60;
  var chapters = JSON.parse(document.getElementById('chapterList').textContent);
  var fixes = document.getElementById('fixes'), pattern = document.getElementById('fixPattern');
  var status = document.getElementById('sendStatus'), errors = document.getElementById('errors');
  var made = 0, pdfAddress = null;
  var $ = function (id) { return document.getElementById(id); };
  var today = function () { var d = new Date(); return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); };

  /* ---- the form ---- */
  function listChapters() {
    var book = form.elements.book.value, pick = $('chapter'), was = pick.value;
    pick.textContent = '';
    pick.add(new Option(book ? 'Choose a chapter' : 'Choose a book first', ''));
    (chapters[book] || []).concat(book ? ['Whole book', 'Something else (name it in the comments)'] : []).forEach(function (t) { pick.add(new Option(t, t)); });
    pick.value = was;
    if (pick.selectedIndex < 0) pick.selectedIndex = 0;
  }
  function addFix(focus) {
    if (fixes.children.length >= MAX_FIXES) return null;
    made++;
    var box = document.createElement('div');
    box.className = 'fix';
    box.setAttribute('role', 'group');
    box.innerHTML = pattern.innerHTML.replace(/__/g, String(made));
    fixes.appendChild(box);
    box.querySelector('.fix-remove').addEventListener('click', function () {
      box.remove(); number(); save();
      $('addFix').focus();
    });
    number();
    if (focus) box.querySelector('input').focus();
    return box;
  }
  function number() {
    Array.prototype.forEach.call(fixes.children, function (box, i) {
      box.setAttribute('aria-label', 'Correction ' + (i + 1));
      box.querySelector('h3').textContent = 'Correction ' + (i + 1);
      box.querySelector('.fix-remove').textContent = 'Remove correction ' + (i + 1);
    });
  }
  function fixList() {
    return Array.prototype.map.call(fixes.children, function (box) {
      var v = {};
      box.querySelectorAll('[data-f]').forEach(function (el) { v[el.dataset.f] = el.value.trim(); });
      return v;
    });
  }
  var filled = function (f) { return f.where || f.problem || f.change; };
  function values() {
    var v = {};
    Array.prototype.forEach.call(form.elements, function (el) {
      if (!el.name || el.name === 'website') return;
      if (el.type === 'radio') { if (el.checked) v[el.name] = el.value; }
      else if (el.type === 'checkbox') { if (el.name === 'iam') { if (el.checked) (v.iam = v.iam || []).push(el.value); } else v[el.name] = el.checked; }
      else v[el.name] = el.value.trim();
    });
    v.fixes = fixList();
    return v;
  }

  /* ---- the draft, on this device only ---- */
  var timer;
  function save() {
    clearTimeout(timer);
    timer = setTimeout(function () { try { localStorage.setItem(DRAFT, JSON.stringify(values())); } catch (e) {} }, 300);
  }
  function dropDraft() { clearTimeout(timer); try { localStorage.removeItem(DRAFT); } catch (e) {} }
  function load() {
    var v = null;
    try { v = JSON.parse(localStorage.getItem(DRAFT)); } catch (e) {}
    if (!v || typeof v !== 'object') return false;
    if (v.book) form.elements.book.value = v.book;
    listChapters();
    Array.prototype.forEach.call(form.elements, function (el) {
      if (!el.name || el.name === 'website' || !(el.name in v)) return;
      if (el.type === 'radio') el.checked = v[el.name] === el.value;
      else if (el.type === 'checkbox') el.checked = el.name === 'iam' ? v.iam.indexOf(el.value) >= 0 : !!v[el.name];
      else el.value = v[el.name];
    });
    (Array.isArray(v.fixes) ? v.fixes : []).forEach(function (f) {
      var box = addFix(false);
      if (box) box.querySelectorAll('[data-f]').forEach(function (el) { el.value = f[el.dataset.f] || ''; });
    });
    return true;
  }

  /* ---- the sign-off: the values are the parts that REVIEWER_SIGNOFF.md and _tools/reviewers.json use ---- */
  var SIGNED = { 'Whole chapter': 'the whole chapter', 'Critical steps only': 'the starred steps only', 'Questions and rationales': 'the practice questions and their answers only' };
  var FIXES = 'Ready once the fixes I listed are made', MAJOR = 'In need of major changes, then another review';
  var oneChapter = function (v) { return /^(Chapter|Appendix) /.test(v.chapter || ''); };
  var signs = function (v) { return oneChapter(v) && SIGNED[v.signoff] || ''; };

  /* ---- what must be filled in ---- */
  function problems(v) {
    var out = [];
    var need = function (ok, id, text) { if (!ok) out.push([id, text]); };
    need(v.name, 'name', 'Enter your name.');
    need(/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v.email || ''), 'email', 'Enter your email address, such as name@example.com.');
    need(v.book, 'book-1', 'Choose the book you reviewed.');
    need(v.chapter, 'chapter', 'Choose the chapter you reviewed.');
    need(v.harm, 'harm-1', 'Say whether you found a patient safety concern.');
    need(!(v.harm === 'Yes' || v.harm === 'Not sure') || v.harm_detail, 'harm_detail', 'Describe the patient safety concern.');
    need(v.outcome, 'outcome-1', 'Choose your overall recommendation.');
    need(!oneChapter(v) || v.signoff, 'signoff-1', 'Say whether you sign off on this chapter.');
    if (signs(v)) {      /* a sign-off is published, so it must agree with the rest of the form */
      var no = ' If not, choose “No, comments only” for the sign-off.';
      need(v.credentials, 'credentials', 'Enter your credentials. They are published with your sign-off.');
      need((v.iam || []).join() !== 'Nursing student', 'signoff-4', 'A sign-off has to come from a qualified professional. As a student, choose “No, comments only”. Your comments still count.');
      need(v.signoff !== 'Whole chapter' || v.amount === 'All of it', 'amount-1', 'To sign off on the whole chapter, confirm that you read all of it.' + no);
      need(v.outcome !== MAJOR, 'signoff-4', 'You asked for major changes and another review, so choose “No, comments only” for the sign-off this time.');
      need(!(v.harm === 'Yes' || v.harm === 'Not sure') || v.outcome !== 'Ready to use as it is', 'outcome-2', 'You reported a safety concern. To sign off, choose “' + FIXES + '”.' + no);
      need(v.outcome !== FIXES || v.harm_detail || v.fixes.some(filled), 'addFix', 'Your sign-off depends on fixes. List at least one in section 5.');
      need(v.credit !== 'No', 'credit-1', 'A sign-off is published with your name. Choose Yes to be named.' + no);
    }
    need(v.credit, 'credit-1', 'Say whether you may be named as a reviewer.');
    need(!(v.credit === 'Yes' && v.bio) || v.bio_ok, 'bio_ok-1', 'Say whether your bio may be posted on the website.');
    need(v.agree, 'agree', 'Tick the box to agree that your suggestions may be used in the book.');
    return out;
  }
  function check(v) {
    var list = problems(v);
    form.querySelectorAll('[aria-invalid]').forEach(function (el) { el.removeAttribute('aria-invalid'); });
    errors.hidden = !list.length;
    if (!list.length) return true;
    errors.innerHTML = '<h2>Please finish these ' + (list.length === 1 ? 'items' : list.length + ' items') + ' first</h2><ul></ul>';
    if (list.length === 1) errors.querySelector('h2').textContent = 'Please finish this item first';
    list.forEach(function (p) {
      var li = document.createElement('li'), a = document.createElement('a'), el = $(p[0]);
      a.href = '#' + p[0]; a.textContent = p[1];
      a.addEventListener('click', function (e) { e.preventDefault(); el.scrollIntoView({ block: 'center' }); el.focus({ preventScroll: true }); });
      el.setAttribute('aria-invalid', 'true');
      li.appendChild(a); errors.querySelector('ul').appendChild(li);
    });
    errors.focus();
    return false;
  }

  /* ---- the review as a list of parts: the PDF and the email text are both made from it ---- */
  var RATINGS = Array.prototype.map.call(form.querySelectorAll('.rate'), function (row) {
    return { name: row.dataset.rate, title: row.querySelector('b').textContent.replace(/\.$/, '') };
  });
  function parts(v) {
    var no = 'Not answered', p = [];
    var fact = function (k, t) { p.push({ kind: 'fact', k: k, t: t || no }); };
    var note = function (k, t) { p.push({ kind: 'note', k: k, t: t || no }); };
    var head = function (t) { p.push({ kind: 'head', t: t }); };
    head('Reviewer');
    fact('Name', v.name + (v.credentials ? ', ' + v.credentials : ''));
    fact('Role and workplace', v.role); fact('Province or territory', v.province); fact('Email', v.email);
    fact('Expertise', v.expertise); fact('Background', (v.iam || []).join(', '));
    head('What was reviewed');
    fact('Book', v.book); fact('Chapter', v.chapter); fact('Amount read', v.amount); fact('Version read', v.version); fact('Date of review', today());
    head('Recommendation');
    fact('Overall', v.outcome);
    var part = signs(v), whole = !problems(v).length, later = v.outcome === FIXES;
    if (oneChapter(v)) fact('Sign-off', part ? 'Yes, ' + part + (later ? ', once the listed fixes are made' : '') + (whole ? '' : ' (not valid: this form is not finished)') : v.signoff === 'No' ? 'No, comments only' : '');
    fact('Will check the revision', v.again);
    head('Patient safety');
    fact('Risk of patient harm', v.harm);
    if (v.harm_detail) note('Details', v.harm_detail);
    head('Ratings');
    RATINGS.forEach(function (r) { p.push({ kind: 'rate', k: r.title, t: v[r.name] || no }); });
    head('Specific corrections');
    var list = v.fixes.filter(filled);
    if (!list.length) p.push({ kind: 'text', t: 'None listed.' });
    list.forEach(function (f, i) {
      p.push({ kind: 'sub', t: (i + 1) + '. ' + (f.where || 'No page given') + (f.priority ? '  |  ' + f.priority : '') });
      note('Problem', f.problem); note('Suggested change and source', f.change);
    });
    head('Overall comments');
    note('What works well', v.works_well); note('One change that would help the most', v.top_change); note('Missing, or longer than it needs to be', v.missing);
    head('Credit and permission');
    fact('May be named', v.credit); if (v.credit === 'Yes') fact('Show name as', v.credit_as || v.name + (v.credentials ? ', ' + v.credentials : ''));
    if (v.credit === 'Yes') { note('Bio for the website', v.bio); if (v.bio) fact('Bio may be posted', v.bio_ok); }
    fact('May be quoted', v.quote); fact('Conflict of interest', (v.conflict || no) + (v.conflict_detail ? ': ' + v.conflict_detail : ''));
    if (part && whole) p.push({ kind: 'text', t: (v.credit_as || v.name + ', ' + v.credentials) + ' signed off on ' + part + ' (' + v.book + ', ' + v.chapter + ') on ' + today() + (later ? ', on condition that the fixes listed in this review are made' : '') +
      '. The reviewer confirmed having checked it against current practice, within their expertise, and being comfortable having students learn from it. The sign-off may be published with their name, credentials and the date.' });
    p.push({ kind: 'text', t: v.agree
      ? v.name + ' agreed on ' + today() + ' that these suggestions may be used in the book, which is shared under a CC BY-NC-SA 4.0 licence, and confirmed that this review is their own professional opinion and does not speak for their employer.'
      : 'The reviewer has not agreed to the use of these suggestions.' });
    return p;
  }
  function plain(list) {
    return list.map(function (p) {
      if (p.kind === 'head') return '\n' + p.t.toUpperCase();
      if (p.kind === 'sub') return '\n' + p.t;
      if (p.kind === 'text') return p.t;
      return p.k + ': ' + p.t;
    }).join('\n').trim();
  }

  /* ---- the PDF ---- */
  var tools;
  function script(src) {
    return new Promise(function (ok, no) {
      var s = document.createElement('script');
      s.src = src; s.onload = ok; s.onerror = function () { s.remove(); no(new Error('Could not load ' + src)); };
      document.head.appendChild(s);
    });
  }
  function bytes(src) { return fetch(src).then(function (r) { if (!r.ok) throw new Error(src + ': ' + r.status); return r.arrayBuffer(); }); }
  function getTools() {
    if (!tools) {
      tools = Promise.all([script('review-form/pdf-lib.min.js'), script('review-form/fontkit.min.js'), bytes('review-form/liberation-sans-regular.ttf'), bytes('review-form/liberation-sans-bold.ttf')]);
      tools.catch(function () { tools = null; });
    }
    return tools;
  }
  async function makePdf(v) {
    var got = await getTools(), L = window.PDFLib, pdf = await L.PDFDocument.create();
    pdf.registerFontkit(window.fontkit);
    var reg = await pdf.embedFont(got[2]), bold = await pdf.embedFont(got[3]);
    var known = new Set(reg.getCharacterSet());
    var SUP = '⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻';
    var clean = function (s) {
      s = String(s).replace(/[⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻]+/g, function (run) {      /* K⁺ and 10⁹ have no letters in this font: K+ and 10^9 */
        if (Array.from(run).every(function (c) { return known.has(c.codePointAt(0)); })) return run;
        var t = Array.from(run).map(function (c) { return '0123456789+-'[SUP.indexOf(c)]; }).join('');
        return (/^[+-]$/.test(t) ? '' : '^') + t;
      });
      return Array.from(s.normalize('NFC').replace(/\r\n?/g, '\n').replace(/\t/g, '    ').replace(/[\u2713\u2714]/g, 'yes').replace(/[\u200b-\u200f\ufe0e\ufe0f]/g, ''))
        .map(function (c) { return c === '\n' || known.has(c.codePointAt(0)) ? c : '\u25a1'; }).join('');
    };
    var navy = L.rgb(.118, .227, .373), ink = L.rgb(.122, .161, .2), grey = L.rgb(.325, .376, .439), rule = L.rgb(.835, .863, .894), red = L.rgb(.631, .133, .106);
    var W = 612, H = 792, M = 54, right = W - M, page, y;
    var newPage = function () { page = pdf.addPage([W, H]); y = H - M; };
    var room = function (h) { if (y - h < M + 14) newPage(); };
    var wrap = function (text, font, size, width) {
      var out = [];
      clean(text).split('\n').forEach(function (para) {
        var line = '';
        var words = [];
        para.split(/(?<= )/).forEach(function (w) { if (w.length > 40) words.push.apply(words, w.split(/(?<=[\/-])/)); else words.push(w); });   /* web addresses break after / or - */
        words.forEach(function (word) {
          if (font.widthOfTextAtSize((line + word).trimEnd(), size) <= width) { line += word; return; }
          if (line) { out.push(line.trimEnd()); line = ''; }
          Array.from(word).forEach(function (c) {      /* a word wider than the line, such as a long web address */
            if (font.widthOfTextAtSize((line + c).trimEnd(), size) > width) { out.push(line); line = ''; }
            line += c;
          });
        });
        out.push(line.trimEnd());
      });
      return out;
    };
    var write = function (text, o) {
      var size = o.size || 10, font = o.bold ? bold : reg, step = size * 1.38, x = o.x || M;
      wrap(text, font, size, o.width || right - x).forEach(function (line) {
        room(step);
        page.drawText(line, { x: x, y: y - size, size: size, font: font, color: o.color || ink });
        y -= step;
      });
    };
    var list = parts(v), KEY = 150;
    newPage();
    write('Textbook Review', { size: 20, bold: true, color: navy });
    y -= 2;
    write(v.book ? v.book + (v.chapter ? ', ' + v.chapter : '') : 'opensourcenursing.ca', { size: 11, color: grey });
    if (signs(v) && !problems(v).length) { y -= 4; write('Signed off: ' + signs(v) + (v.outcome === FIXES ? ', once the listed fixes are made' : ''), { size: 11, bold: true, color: navy }); }
    if (v.harm === 'Yes' || v.harm === 'Not sure') { y -= 4; write('Patient safety concern reported: see Patient safety below.', { size: 11, bold: true, color: red }); }
    list.forEach(function (p) {
      if (p.kind === 'head') {
        room(64); y -= 13;
        page.drawLine({ start: { x: M, y: y }, end: { x: right, y: y }, thickness: 1.2, color: navy });
        y -= 7; write(p.t, { size: 13, bold: true, color: navy }); y -= 2;
      } else if (p.kind === 'sub') { room(48); y -= 6; write(p.t, { size: 10.5, bold: true }); }
      else if (p.kind === 'text') { write(p.t, {}); }
      else if (p.kind === 'note') { room(30); write(p.k, { size: 9.5, bold: true, color: grey }); write(p.t, {}); y -= 4; }
      else {
        var lines = wrap(p.t, reg, 10, right - M - KEY), keys = wrap(p.k, bold, 10, KEY - 8), n = Math.max(lines.length, keys.length);
        room(Math.min(n, 4) * 13.8 + 4);
        for (var i = 0; i < n; i++) {
          room(13.8);
          if (keys[i]) page.drawText(keys[i], { x: M, y: y - 10, size: 10, font: bold, color: ink });
          if (lines[i]) page.drawText(lines[i], { x: M + KEY, y: y - 10, size: 10, font: p.kind === 'rate' && p.t === 'Major fixes' ? bold : reg, color: p.kind === 'rate' && p.t === 'Major fixes' ? red : ink });
          y -= 13.8;
        }
        page.drawLine({ start: { x: M, y: y - 1.5 }, end: { x: right, y: y - 1.5 }, thickness: .5, color: rule });
        y -= 4;
      }
    });
    var all = pdf.getPages();
    all.forEach(function (pg, i) {
      var foot = 'Page ' + (i + 1) + ' of ' + all.length;
      pg.drawText('Textbook review  |  opensourcenursing.ca  |  ' + today(), { x: M, y: 34, size: 8.5, font: reg, color: grey });
      pg.drawText(foot, { x: right - reg.widthOfTextAtSize(foot, 8.5), y: 34, size: 8.5, font: reg, color: grey });
    });
    pdf.setTitle('Textbook review: ' + (v.book || '') + (v.chapter ? ', ' + v.chapter : ''));
    pdf.setAuthor(v.name || 'Reviewer'); pdf.setLanguage('en-CA'); pdf.setCreator('opensourcenursing.ca/review');
    return new Blob([await pdf.save()], { type: 'application/pdf' });
  }
  function fileName(v) {
    var short = { 'Medical-Surgical Nursing': 'Med-Surg', 'Clinical Nursing Skills': 'Clinical_Skills', 'Survival Math': 'Survival_Math' }[v.book] || 'Textbook';
    var ch = (v.chapter || '').split(':')[0], who = (v.name || 'Reviewer').normalize('NFD').replace(/[^A-Za-z0-9 -]/g, '');
    return ['Review', short, ch, who, today()].filter(Boolean).join('_').replace(/[^A-Za-z0-9_-]+/g, '_') + '.pdf';
  }
  function download(blob, name) {
    if (pdfAddress) URL.revokeObjectURL(pdfAddress);
    pdfAddress = URL.createObjectURL(blob);
    var a = document.createElement('a');
    a.href = pdfAddress; a.download = name;
    document.body.appendChild(a); a.click(); a.remove();
  }

  /* ---- sending ---- */
  function busy(on, text) {
    ['sendBtn', 'saveBtn', 'clearBtn'].forEach(function (id) { $(id).disabled = on; });
    status.className = 'send-status'; status.textContent = text || '';
  }
  function copyButton(blob, name) {
    var b = document.createElement('button');
    b.type = 'button'; b.className = 'btn outline'; b.textContent = 'Download your PDF';
    b.addEventListener('click', function () { download(blob, name); });
    return b;
  }
  form.addEventListener('submit', async function (e) {
    e.preventDefault();
    var v = values();
    if (!check(v)) return;
    busy(true, 'Making the PDF and sending it…');
    var blob, name = fileName(v);
    try { blob = await makePdf(v); }
    catch (err) {
      busy(false);
      status.className = 'send-status bad';
      status.textContent = 'The PDF could not be made. Check your internet connection and try again. Your answers are still here.';
      return;
    }
    var body = new FormData();
    body.append('pdf', blob, name);
    body.append('text', plain(parts(v)));
    ['name', 'email', 'book', 'chapter', 'outcome', 'harm'].forEach(function (k) { body.append(k, v[k] || ''); });
    body.append('signoff', signs(v) ? signs(v) + (v.outcome === FIXES ? ', once the listed fixes are made' : '') : '');
    body.append('website', form.elements.website.value);
    var ok = false, why = '';
    try {
      var res = await fetch('/api/review', { method: 'POST', body: body });
      var said = await res.json().catch(function () { return {}; });
      ok = res.ok && said.ok === true; why = said.message || '';
    } catch (err) {}
    busy(false);
    if (ok) {
      dropDraft();
      var done = $('done');
      done.querySelector('.done-actions').replaceChildren(copyButton(blob, name));
      form.hidden = true; $('intro').hidden = true; done.hidden = false; done.focus(); window.scrollTo(0, 0);
      return;
    }
    download(blob, name);
    status.className = 'send-status bad';
    status.textContent = (why ? why + ' ' : 'The review could not be sent. ') + 'Your PDF has been downloaded instead. Please attach it to an email to ' + MAIL + '. Your answers are still here.';
    var row = document.createElement('div'), a = document.createElement('a');
    row.className = 'btn-row';
    a.className = 'btn'; a.href = 'mailto:' + MAIL + '?subject=' + encodeURIComponent('Textbook review: ' + v.book + ', ' + v.chapter); a.textContent = 'Start the email';
    row.append(a, copyButton(blob, name)); status.appendChild(row);
  });
  $('saveBtn').addEventListener('click', async function () {
    var v = values();
    busy(true, 'Making the PDF…');
    try { download(await makePdf(v), fileName(v)); busy(false, 'The PDF has been downloaded. It has not been sent.'); }
    catch (err) { busy(false, 'The PDF could not be made. Check your internet connection and try again.'); }
  });
  $('clearBtn').addEventListener('click', function () { $('clearAsk').hidden = false; $('clearYes').focus(); });
  $('clearNo').addEventListener('click', function () { $('clearAsk').hidden = true; $('clearBtn').focus(); });
  $('clearYes').addEventListener('click', function () {
    form.reset(); fixes.textContent = ''; addFix(false); listChapters(); dropDraft(); errors.hidden = true; reveal();
    $('clearAsk').hidden = true; busy(false, 'The form is empty.'); $('name').focus();
  });
  $('addFix').addEventListener('click', function () { addFix(true); });
  $('another').addEventListener('click', function () {      /* the same reviewer, the next chapter */
    ['chapter', 'harm_detail', 'works_well', 'top_change', 'missing'].forEach(function (k) { form.elements[k].value = ''; });
    form.querySelectorAll('.rate input, input[name=harm], input[name=outcome], input[name=signoff], input[name=again], input[name=amount]').forEach(function (el) { el.checked = false; });
    form.elements.agree.checked = false;
    fixes.textContent = ''; addFix(false); reveal(); busy(false);
    $('done').hidden = true; form.hidden = false; $('intro').hidden = false;
    $('chapter').scrollIntoView({ block: 'center' }); $('chapter').focus({ preventScroll: true });
  });

  /* questions that depend on an answer */
  function reveal() {
    var harm = form.elements.harm.value;
    $('harmBox').hidden = !(harm === 'Yes' || harm === 'Not sure');
    var v = { chapter: $('chapter').value }, skills = form.elements.book.value === 'Clinical Nursing Skills';
    $('signBox').hidden = !oneChapter(v); $('signNote').hidden = !v.chapter || oneChapter(v);
    $('signSteps').hidden = !skills; if (!skills) $('signoff-2').checked = false;      /* only the skills book has starred steps */
    $('creditBox').hidden = form.elements.credit.value !== 'Yes';
    $('bioBox').hidden = !form.elements.bio.value.trim();
    $('conflictBox').hidden = form.elements.conflict.value !== 'Yes';
  }
  form.addEventListener('input', function (e) { if (e.target.name === 'bio') reveal(); save(); });
  form.addEventListener('change', function (e) { if (e.target.name === 'book') listChapters(); reveal(); save(); });

  if (load()) $('draftNote').hidden = false;
  if (!fixes.children.length) addFix(false);
  /* a link can choose the book and chapter: /review?book=med&chapter=6 */
  var q = new URLSearchParams(location.search), wanted = { med: 'Medical-Surgical Nursing', skills: 'Clinical Nursing Skills', math: 'Survival Math' }[q.get('book')];
  if (wanted) {
    form.elements.book.value = wanted; listChapters();
    var hit = chapters[wanted].find(function (t) { return t.indexOf('Chapter ' + q.get('chapter') + ':') === 0; });
    if (hit) $('chapter').value = hit;
  } else listChapters();
  reveal();
  $('sendBtn').disabled = false;
})();
