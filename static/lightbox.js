/* Screenshot lightbox: click any gallery image to see it large.
   Close with the × button, Escape or a backdrop click; browse with the on-screen
   ‹/› buttons or the Left/Right arrow keys among the page's screenshots.
   Zoom with the mouse wheel, pinch on touch screens, double-click/tap to toggle,
   drag to pan while zoomed. No dependencies. */
(function () {
  "use strict";

  var shots = Array.prototype.slice.call(document.querySelectorAll(".shots img"));
  if (!shots.length) return;

  var MAX = 6, MIN = 1;
  var dlg = document.createElement("dialog");
  dlg.className = "lb";
  dlg.setAttribute("aria-label", "Ảnh phóng to");
  dlg.innerHTML =
    '<div class="lb-bar">' +
      '<p class="lb-caption"></p>' +
      '<button type="button" class="lb-close" aria-label="Đóng ảnh">×</button>' +
    '</div>' +
    '<button type="button" class="lb-nav lb-prev" aria-label="Ảnh trước">‹</button>' +
    '<figure class="lb-stage"><img alt=""></figure>' +
    '<button type="button" class="lb-nav lb-next" aria-label="Ảnh sau">›</button>' +
    '<p class="lb-hint">← → chuyển ảnh · Esc hoặc × để đóng · cuộn/chụm để phóng to · kéo để di chuyển</p>';
  document.body.appendChild(dlg);

  var img = dlg.querySelector(".lb-stage img");
  var stage = dlg.querySelector(".lb-stage");
  var caption = dlg.querySelector(".lb-caption");
  var prevBtn = dlg.querySelector(".lb-prev");
  var nextBtn = dlg.querySelector(".lb-next");
  var scale = 1, tx = 0, ty = 0, current = 0;

  var items = shots.map(function (shot) {
    var figure = shot.closest("figure");
    var cap = figure ? (figure.querySelector("figcaption") || {}).textContent || "" : "";
    return { src: shot.currentSrc || shot.src, alt: shot.alt || "", text: cap };
  });
  if (items.length < 2) {
    prevBtn.hidden = true;
    nextBtn.hidden = true;
  }

  function apply() {
    img.style.transform = "translate(" + tx + "px," + ty + "px) scale(" + scale + ")";
    img.style.cursor = scale > 1 ? "grab" : "zoom-in";
  }

  function reset() { scale = 1; tx = ty = 0; apply(); }

  function clamp() {
    if (scale <= 1) { scale = 1; tx = ty = 0; return; }
    var r = stage.getBoundingClientRect();
    var maxX = (r.width * (scale - 1)) / 2;
    var maxY = (r.height * (scale - 1)) / 2;
    tx = Math.max(-maxX, Math.min(maxX, tx));
    ty = Math.max(-maxY, Math.min(maxY, ty));
  }

  // Zoom keeping the point under the cursor/hold fixed.
  function zoomAt(next, clientX, clientY) {
    next = Math.max(MIN, Math.min(MAX, next));
    var r = stage.getBoundingClientRect();
    var cx = clientX - r.left - r.width / 2;
    var cy = clientY - r.top - r.height / 2;
    var k = next / scale;
    tx = cx - (cx - tx) * k;
    ty = cy - (cy - ty) * k;
    scale = next;
    clamp();
    apply();
  }

  function center() {
    var r = stage.getBoundingClientRect();
    return [r.left + r.width / 2, r.top + r.height / 2];
  }

  function show(i) {
    if (!items.length) return;
    current = (i % items.length + items.length) % items.length;
    var it = items[current];
    img.src = it.src;
    img.alt = it.alt;
    caption.textContent = it.text;
    reset();
  }

  function open(i) {
    show(i);
    if (typeof dlg.showModal === "function") dlg.showModal();
    else dlg.setAttribute("open", "");
    dlg.querySelector(".lb-close").focus();
  }

  shots.forEach(function (shot, index) {
    shot.classList.add("lb-source");
    shot.tabIndex = 0;
    shot.setAttribute("role", "button");
    shot.setAttribute("aria-label", "Xem ảnh lớn: " + (shot.alt || ("ảnh " + (index + 1))));
    function go() { open(index); }
    shot.addEventListener("click", go);
    shot.addEventListener("keydown", function (e) {
      if (e.key === "Enter" || e.key === " ") { e.preventDefault(); go(); }
    });
  });

  dlg.addEventListener("close", reset);
  dlg.addEventListener("click", function (e) {
    // the stage covers the middle row, so clicking the empty area around the
    // picture is the backdrop; a click that ended a pan must not close it
    if ((e.target === dlg || e.target === stage) && !dragged) dlg.close();
  });
  dlg.querySelector(".lb-close").addEventListener("click", function () { dlg.close(); });
  prevBtn.addEventListener("click", function (e) { e.stopPropagation(); show(current - 1); });
  nextBtn.addEventListener("click", function (e) { e.stopPropagation(); show(current + 1); });
  dlg.addEventListener("cancel", function (e) { e.preventDefault(); dlg.close(); });
  // No zoom buttons: wheel, pinch, double-click and +/-/0 keep it keyboard usable.
  dlg.addEventListener("keydown", function (e) {
    var c = center();
    if (e.key === "+" || e.key === "=") { e.preventDefault(); zoomAt(scale * 1.4, c[0], c[1]); }
    else if (e.key === "-" || e.key === "_") { e.preventDefault(); zoomAt(scale / 1.4, c[0], c[1]); }
    else if (e.key === "0") { e.preventDefault(); reset(); }
  });
  document.addEventListener("keydown", function (e) {
    if (!dlg.hasAttribute("open")) return;
    if (e.key === "Escape") { e.preventDefault(); dlg.close(); }
    else if (e.key === "ArrowLeft") { e.preventDefault(); show(current - 1); }
    else if (e.key === "ArrowRight") { e.preventDefault(); show(current + 1); }
  });

  dlg.addEventListener("wheel", function (e) {
    e.preventDefault();
    var factor = Math.exp(-e.deltaY * 0.0016);
    zoomAt(scale * factor, e.clientX, e.clientY);
  }, { passive: false });

  dlg.addEventListener("dblclick", function (e) {
    if (scale > 1) reset();
    else zoomAt(2.5, e.clientX, e.clientY);
  });

  // Pointer handling: drag to pan, two pointers pinch to zoom.
  var pointers = new Map();
  var start = null;
  var dragged = false;

  stage.addEventListener("pointerdown", function (e) {
    // capture is optional: it throws for pointers the browser is not tracking
    try { stage.setPointerCapture(e.pointerId); } catch (err) { /* keep going */ }
    pointers.set(e.pointerId, { x: e.clientX, y: e.clientY });
    if (pointers.size === 1) {
      start = { x: e.clientX, y: e.clientY, tx: tx, ty: ty };
      if (scale > 1) stage.classList.add("dragging");
    } else if (pointers.size === 2) {
      var pts = Array.from(pointers.values());
      start = { dist: Math.hypot(pts[0].x - pts[1].x, pts[0].y - pts[1].y), scale: scale };
    }
  });

  stage.addEventListener("pointermove", function (e) {
    if (!pointers.has(e.pointerId)) return;
    pointers.set(e.pointerId, { x: e.clientX, y: e.clientY });
    if (pointers.size === 2 && start && start.dist) {
      var pts = Array.from(pointers.values());
      var dist = Math.hypot(pts[0].x - pts[1].x, pts[0].y - pts[1].y);
      zoomAt(start.scale * (dist / start.dist),
             (pts[0].x + pts[1].x) / 2, (pts[0].y + pts[1].y) / 2);
    } else if (pointers.size === 1 && start && scale > 1) {
      tx = start.tx + (e.clientX - start.x);
      ty = start.ty + (e.clientY - start.y);
      if (Math.abs(tx - start.tx) > 5 || Math.abs(ty - start.ty) > 5) dragged = true;
      clamp();
      apply();
    }
  });

  function release(e) {
    pointers.delete(e.pointerId);
    if (pointers.size === 0) {
      start = null;
      stage.classList.remove("dragging");
      setTimeout(function () { dragged = false; }, 0);
    }
    else if (pointers.size === 1) {
      var p = Array.from(pointers.values())[0];
      start = { x: p.x, y: p.y, tx: tx, ty: ty };
    }
  }
  stage.addEventListener("pointerup", release);
  stage.addEventListener("pointercancel", release);

  apply();
})();
