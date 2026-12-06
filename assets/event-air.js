// Faint threads that drift slowly in the side margins of the symposium page.
// Drawn only outside the content column and stopped for prefers-reduced-motion.
(() => {
  const canvas = document.querySelector('.ev-air');
  if (!canvas || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const ctx = canvas.getContext('2d');
  const COUNT = 90, CONTENT = 1240;
  let w = 0, h = 0, margin = 0, t = 0;
  const threads = [];

  function resize() {
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    w = innerWidth; h = innerHeight;
    margin = Math.max(0, (w - CONTENT) / 2) + Math.min(56, Math.max(20, w * 0.035));
    canvas.width = w * dpr; canvas.height = h * dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    // fade the threads out before they reach the text
    const inner = margin + 24;
    const mask = `linear-gradient(90deg,#000 0,#000 ${margin * 0.55}px,transparent ${inner}px,transparent ${w - inner}px,#000 ${w - margin * 0.55}px,#000 100%)`;
    canvas.style.maskImage = canvas.style.webkitMaskImage = mask;
    canvas.style.display = margin < 90 ? 'none' : '';
  }

  function spawn(p) {
    const left = Math.random() < 0.5;
    p.x = left ? Math.random() * margin : w - Math.random() * margin;
    p.y = Math.random() * h;
    p.age = 0;
    p.life = 260 + Math.random() * 420;
    p.blue = Math.random() < 0.18;
    return p;
  }

  // a smooth, slowly changing direction field
  function angle(x, y) {
    return Math.sin(x * 0.0035 + t * 0.00021) * 1.4
         + Math.cos(y * 0.0042 - t * 0.00017) * 1.2
         + Math.sin((x + y) * 0.0016 + t * 0.00009) - 1.2;
  }

  function frame() {
    t += 16;
    ctx.globalCompositeOperation = 'destination-out';
    ctx.fillStyle = 'rgba(0,0,0,0.014)';
    ctx.fillRect(0, 0, w, h);
    ctx.globalCompositeOperation = 'source-over';
    ctx.lineWidth = 0.8;
    for (const p of threads) {
      const a = angle(p.x, p.y);
      const nx = p.x + Math.cos(a) * 0.55, ny = p.y + Math.sin(a) * 0.55;
      const k = Math.sin(Math.PI * p.age / p.life);
      ctx.strokeStyle = p.blue ? `rgba(36,70,184,${0.4 * k})` : `rgba(32,32,30,${0.3 * k})`;
      ctx.beginPath(); ctx.moveTo(p.x, p.y); ctx.lineTo(nx, ny); ctx.stroke();
      p.x = nx; p.y = ny;
      if (++p.age > p.life || p.y < -20 || p.y > h + 20 || p.x < -20 || p.x > w + 20) spawn(p);
    }
    requestAnimationFrame(frame);
  }

  resize();
  for (let i = 0; i < COUNT; i++) { const p = spawn({}); p.age = Math.random() * p.life; threads.push(p); }
  addEventListener('resize', resize);
  requestAnimationFrame(frame);
})();
