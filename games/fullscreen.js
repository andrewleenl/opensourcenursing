/* The game opens when "Play" is pressed, not before: it is a download of 20 to 30 MB. Then the full screen button.
   Without JavaScript, "Play" is a plain link to the game on a page of its own.
   Safari on iPhone does not let a web page or an embedded game go full screen, so a button inside the game does nothing there.
   This button uses real full screen where the device has it. Where it does not, the game fills the whole browser window.
   Use: put data-fullscreen on the box around <a class="game-start" href="play/">, and load fullscreen.css and this file. */
(function () {
  'use strict';
  var stage = document.querySelector('[data-fullscreen]');
  var play = stage && stage.querySelector('.game-start'), frame = null;
  if (!play) return;
  function start() {
    if (frame) return;
    frame = document.createElement('iframe');
    frame.title = play.getAttribute('data-title');
    frame.allow = 'fullscreen; autoplay';
    frame.allowFullscreen = true;
    frame.src = play.href;
    stage.replaceChild(frame, play);
    frame.focus({ preventScroll: true });
  }
  play.addEventListener('click', function (e) {
    if (e.ctrlKey || e.metaKey || e.shiftKey) return;      /* the reader asked for a new tab */
    e.preventDefault(); start();
  });
  var root = document.documentElement, isOpen = false, hidden = [];
  var request = stage.requestFullscreen || stage.webkitRequestFullscreen;
  var allowed = document.fullscreenEnabled || document.webkitFullscreenEnabled;
  var iphone = /iPhone|iPod/.test(navigator.userAgent);
  var installed = navigator.standalone === true;
  stage.classList.add('fs-stage');

  var bar = document.createElement('div');
  bar.className = 'fs-bar';
  bar.innerHTML = '<button type="button" class="fs-open">Full screen</button><p class="fs-tip"></p>';
  stage.parentNode.insertBefore(bar, stage);
  var openBtn = bar.querySelector('.fs-open'), tip = bar.querySelector('.fs-tip');
  tip.textContent = !iphone ? 'On a phone or tablet, turn it sideways.'
    : installed ? 'Turn your phone sideways.'
    : 'Turn your phone sideways. To hide the browser bars as well, tap Share, then Add to Home Screen, and open the game from there.';

  var closeBtn = document.createElement('button');
  closeBtn.type = 'button';
  closeBtn.className = 'fs-close';
  closeBtn.title = 'Close full screen';
  closeBtn.innerHTML = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M4 4l12 12M16 4L4 16" stroke="currentColor" stroke-width="3" stroke-linecap="round"/></svg><span>Close full screen</span>';
  stage.appendChild(closeBtn);

  function realElement() { return document.fullscreenElement || document.webkitFullscreenElement; }

  /* Keep the keyboard and screen readers out of the page behind the game. */
  function hideRest(on) {
    if (!on) { hidden.forEach(function (n) { n.inert = false; }); hidden = []; return; }
    for (var n = stage; n && n !== document.body; n = n.parentElement) {
      Array.prototype.forEach.call(n.parentElement.children, function (s) {
        if (s !== n && !s.inert) { s.inert = true; hidden.push(s); }
      });
    }
  }

  function setOpen(on) {
    if (on === isOpen) return;
    isOpen = on;
    stage.classList.toggle('fs-full', on);
    root.classList.toggle('fs-on', on);
    hideRest(on);
    if (on) frame.focus({ preventScroll: true });
    else { openBtn.focus({ preventScroll: true }); stage.scrollIntoView({ block: 'nearest' }); }
  }

  function open() {
    start();
    setOpen(true);
    if (!request || !allowed) return;
    try {
      var p = request.call(stage);
      if (p && p.then) p.then(function () {
        var o = window.screen && screen.orientation;
        if (o && o.lock) o.lock('landscape').catch(function () {});
      }).catch(function () {});      /* refused: the game still fills the window */
    } catch (e) {}
  }

  function close() {
    if (realElement()) {
      var exit = document.exitFullscreen || document.webkitExitFullscreen;
      try { var p = exit.call(document); if (p && p.catch) p.catch(function () {}); } catch (e) {}
      setTimeout(function () { setOpen(false); }, 500);      /* changed() below normally gets there first */
      return;
    }
    setOpen(false);
  }

  /* Leaving real full screen another way (Esc, a swipe) closes the window view too. */
  function changed() { if (!realElement() && isOpen) setOpen(false); }
  document.addEventListener('fullscreenchange', changed);
  document.addEventListener('webkitfullscreenchange', changed);
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && isOpen) close(); });
  openBtn.addEventListener('click', open);
  closeBtn.addEventListener('click', close);
})();
