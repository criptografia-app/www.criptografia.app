// loja.html — LED market ticker (ported from fleet-core): gainers, losers, news, and the desk's majors.
// Data: Binance 24h ticker and CryptoCompare news, both keyless and CORS-friendly.
// No LONG/SHORT suggestions: market data only, not investment advice.
(function () {
  var el = function (id) { return document.getElementById(id); };
  var fmt = function (p) { return Number(p).toLocaleString('en-US', { maximumFractionDigits: p < 10 ? 4 : 2 }); };
  var fpx = function (p) { return p < 0.01 ? p.toExponential(2) : fmt(p); };
  var esc = function (s) { return String(s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };

  function item(sym, px, chg) {
    var up = chg >= 0;
    return '<span class="tk"><span class="sym">' + esc(sym) + '</span><span class="px">$' + px + '</span>' +
      '<span class="chg ' + (up ? 'up' : 'down') + '">' + (up ? '▲ +' : '▼ ') + chg.toFixed(2) + '%</span></span>';
  }
  function lane(id, html, empty) {
    var t = el(id); if (!t) return;
    var h = html || '<span class="tk"><span class="sym">' + empty + '</span></span>';
    t.innerHTML = h + h; // duplicated for a seamless loop
  }

  var movers = { gainers: [], losers: [], desk: [] }, news = [];
  var DESK = ['BTC', 'ETH', 'SOL', 'BNB', 'XRP', 'AVAX', 'POL', 'ARB', 'LINK', 'DOGE', 'ADA', 'LTC'];

  function build() {
    lane('tapeUp', movers.gainers.map(function (m) { return item(m.sym, fpx(m.px), m.chg); }).join(''), 'loading gainers…');
    lane('tapeDn', movers.losers.map(function (m) { return item(m.sym, fpx(m.px), m.chg); }).join(''), 'loading losers…');
    lane('tapeDesk', movers.desk.map(function (m) { return item(m.sym, fpx(m.px), m.chg); }).join(''), 'loading rates…');
    lane('tapeGold', news.slice(0, 10).map(function (n) {
      return '<span class="tk"><span class="tag">NEWS</span><span class="news">' + esc(n.title) +
        (n.source ? ' <small style="color:#3d4550">· ' + esc(n.source) + '</small>' : '') + '</span></span>';
    }).join(''), 'loading news…');
  }

  function fetchMovers() {
    fetch('https://api.binance.com/api/v3/ticker/24hr', { cache: 'no-store' }).then(function (r) { return r.json(); }).then(function (d) {
      var rows = (d || []).filter(function (x) {
        return x.symbol.slice(-4) === 'USDT' && !/(UP|DOWN|BULL|BEAR|USDC|FDUSD|TUSD)USDT$/.test(x.symbol) && parseFloat(x.quoteVolume) > 3e6;
      }).map(function (x) {
        return { sym: x.symbol.slice(0, -4), chg: parseFloat(x.priceChangePercent), px: parseFloat(x.lastPrice) };
      }).filter(function (x) { return isFinite(x.chg) && isFinite(x.px); });
      rows.sort(function (a, b) { return b.chg - a.chg; });
      movers.gainers = rows.slice(0, 20);
      movers.losers = rows.slice(-20).reverse();
      movers.desk = DESK.map(function (s) { return rows.find(function (r) { return r.sym === s; }); }).filter(Boolean);
      build();
    }).catch(function () {});
  }
  function fetchNews() {
    fetch('https://min-api.cryptocompare.com/data/v2/news/?lang=EN&limit=15', { cache: 'no-store' }).then(function (r) { return r.json(); }).then(function (d) {
      news = (d.Data || []).map(function (x) { return { title: (x.title || '').slice(0, 110), source: (x.source_info && x.source_info.name) || x.source || '' }; });
      build();
    }).catch(function () {});
  }
  build();
  fetchMovers(); setInterval(fetchMovers, 30000);
  fetchNews(); setInterval(fetchNews, 180000);

  // One constant speed for every lane; pauses while hovered; still for reduced motion.
  if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var SPEED = 42, LANES = ['tapeUp', 'tapeDn', 'tapeGold', 'tapeDesk'], off = {}, hover = false, last = performance.now();
  document.addEventListener('mouseover', function (e) { if (e.target.closest('.tickers,.token-desk')) hover = true; });
  document.addEventListener('mouseout', function (e) {
    if (e.target.closest('.tickers,.token-desk') && !(e.relatedTarget && e.relatedTarget.closest && e.relatedTarget.closest('.tickers,.token-desk'))) hover = false;
  });
  function frame(now) {
    var dt = Math.min((now - last) / 1000, 0.1); last = now;
    if (!hover) LANES.forEach(function (id) {
      var t = el(id); if (!t) return;
      var half = (t.scrollWidth / 2) || 1, o = (off[id] || 0) - SPEED * dt;
      if (o <= -half) o += half;
      off[id] = o; t.style.transform = 'translateX(' + o + 'px)';
    });
    requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);
})();
