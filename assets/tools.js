// Free in-browser cartoon filter (canvas, the photo never leaves the device) and style quiz.
(function () {
  var c = document.querySelector('[data-toon]');
  if (c) {
    var cv = c.querySelector('[data-canvas]'), ctx = cv.getContext('2d', { willReadFrequently: true });
    var mode = c.querySelector('[data-mode]'), lvl = c.querySelector('[data-level]'), dl = c.querySelector('[data-dl]'), empty = c.querySelector('[data-empty]');
    var src = null, name = 'cartoon';
    function blur(a, w, h, r) { // separable box blur on a Float32 luminance array
      var t = new Float32Array(a.length), o = new Float32Array(a.length), x, y, s, n;
      for (y = 0; y < h; y++) { s = 0; n = 0; for (x = -r; x < w; x++) { if (x + r < w) { s += a[y * w + x + r]; n++; } if (x - r - 1 >= 0) { s -= a[y * w + x - r - 1]; n--; } if (x >= 0) t[y * w + x] = s / n; } }
      for (x = 0; x < w; x++) { s = 0; n = 0; for (y = -r; y < h; y++) { if (y + r < h) { s += t[(y + r) * w + x]; n++; } if (y - r - 1 >= 0) { s -= t[(y - r - 1) * w + x]; n--; } if (y >= 0) o[y * w + x] = s / n; } }
      return o;
    }
    function render() {
      if (!src) return;
      var W = cv.width, H = cv.height;
      ctx.drawImage(src, 0, 0, W, H);
      var im = ctx.getImageData(0, 0, W, H), d = im.data, N = W * H, L = new Float32Array(N), i, k = +lvl.value, m = mode.value;
      for (i = 0; i < N; i++) L[i] = 0.299 * d[i * 4] + 0.587 * d[i * 4 + 1] + 0.114 * d[i * 4 + 2];
      var Ls = blur(L, W, H, 1), E = new Float32Array(N), x, y;
      for (y = 1; y < H - 1; y++) for (x = 1; x < W - 1; x++) {
        i = y * W + x;
        var gx = Ls[i + 1 - W] + 2 * Ls[i + 1] + Ls[i + 1 + W] - Ls[i - 1 - W] - 2 * Ls[i - 1] - Ls[i - 1 + W];
        var gy = Ls[i + W - 1] + 2 * Ls[i + W] + Ls[i + W + 1] - Ls[i - W - 1] - 2 * Ls[i - W] - Ls[i - W + 1];
        E[i] = Math.sqrt(gx * gx + gy * gy);
      }
      if (m === 'sketch') {
        var inv = new Float32Array(N); for (i = 0; i < N; i++) inv[i] = 255 - L[i];
        var B = blur(inv, W, H, 2 + k * 2);
        for (i = 0; i < N; i++) { var v = Math.min(255, L[i] * 255 / Math.max(1, 255 - B[i])); v = v * 0.92 + 20; d[i * 4] = d[i * 4 + 1] = d[i * 4 + 2] = v; }
      } else {
        var q = 255 / (k - 1), thr = 150 - k * 8;
        // smooth colors first for flatter areas
        var ch = [0, 1, 2].map(function (o) { var a = new Float32Array(N); for (var j = 0; j < N; j++) a[j] = d[j * 4 + o]; return blur(a, W, H, 2); });
        for (i = 0; i < N; i++) {
          for (var o = 0; o < 3; o++) {
            var cval = ch[o][i];
            if (m === 'poster') { var avg = (ch[0][i] + ch[1][i] + ch[2][i]) / 3; cval = avg + (cval - avg) * 1.4; }
            d[i * 4 + o] = Math.max(0, Math.min(255, Math.round(cval / q) * q));
          }
          if (m === 'comic' && E[i] > thr) { d[i * 4] = d[i * 4 + 1] = d[i * 4 + 2] = 25; }
        }
      }
      ctx.putImageData(im, 0, 0);
    }
    c.querySelector('[data-file]').addEventListener('change', function (e) {
      var f = e.target.files[0]; if (!f) return;
      name = (f.name || 'cartoon').replace(/\.[^.]+$/, '') + '-cartoon';
      var img = new Image();
      img.onload = function () {
        var s = Math.min(1, 800 / Math.max(img.width, img.height));
        cv.width = Math.round(img.width * s); cv.height = Math.round(img.height * s);
        src = img; empty.hidden = true; dl.disabled = false; render(); URL.revokeObjectURL(img.src);
      };
      img.src = URL.createObjectURL(f);
    });
    mode.addEventListener('change', render); lvl.addEventListener('change', render);
    dl.addEventListener('click', function () { var a = document.createElement('a'); a.download = name + '.png'; a.href = cv.toDataURL('image/png'); a.click(); });
  }
  var qz = document.querySelector('[data-quiz]');
  if (qz) {
    var QD = JSON.parse(qz.querySelector('.quiz-data').textContent), qo = qz.querySelector('[data-out]'), rs = qz.querySelector('[data-reset]');
    var qe = function (s) { var x = document.createElement('div'); x.textContent = s; return x.innerHTML; };
    qz.querySelector('[data-go]').addEventListener('click', function () {
      var tally = {}, order = [];
      qz.querySelectorAll('input[type=radio]:checked').forEach(function (r) {
        if (!(r.value in tally)) { tally[r.value] = 0; order.push(r.value); }
        tally[r.value]++;
      });
      if (!order.length) { var f = qz.querySelector('.chk-q'); if (f) f.scrollIntoView({ behavior: 'smooth', block: 'center' }); return; }
      var best = order.reduce(function (a, b) { return tally[b] > tally[a] ? b : a; });
      var r = QD.res[best];
      qo.hidden = false;
      qo.innerHTML = '<div class="qres">' + (r.img ? '<img src="/assets/img/' + r.img + '.webp" alt="" width="120" height="120">' : '') +
        '<div><div>' + qe(QD.result) + '</div><div class="lvl">' + qe(r.h) + '</div><p>' + qe(r.p) + '</p>' +
        '<a class="btn btn-primary" href="' + r.u + '">' + qe(QD.read) + ' →</a></div></div>';
      if (rs) rs.hidden = false;
      qo.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    });
    if (rs) rs.addEventListener('click', function () {
      qz.querySelectorAll('input[type=radio]').forEach(function (r) { r.checked = false; });
      qo.hidden = true; rs.hidden = true; qz.scrollIntoView({ behavior: 'smooth' });
    });
  }
})();
