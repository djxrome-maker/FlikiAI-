// Renders ad.html frame by frame with Playwright and pipes the frames into ffmpeg.
//   node render.js video out/visual.mp4          -> silent 30fps H.264 video
//   node render.js stills out/stills 0.6 3 7.5   -> PNG stills at the given seconds
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path');
const fs = require('fs');

const FPS = 30, DUR = 29.5;
const [mode, out, ...times] = process.argv.slice(2);

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.join(__dirname, 'ad.html'));
  await page.evaluate(() => document.fonts.ready);

  if (mode === 'stills') {
    fs.mkdirSync(out, { recursive: true });
    for (const t of times) {
      await page.evaluate(x => window.renderAt(x), +t);
      await page.screenshot({ path: path.join(out, `t${(+t).toFixed(2)}.png`) });
    }
  } else {
    const from = +(times[0] || 0), to = +(times[1] || DUR);
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
      '-vf', 'noise=alls=2:allf=t,format=yuv420p', '-c:v', 'libx264', '-preset', 'slow', '-crf', '19', '-maxrate', '9M', '-bufsize', '18M', '-profile:v', 'high', '-r', String(FPS), out],
      { stdio: ['pipe', 'inherit', 'inherit'] });
    const n0 = Math.round(from * FPS), n1 = Math.round(to * FPS);
    for (let i = n0; i < n1; i++) {
      await page.evaluate(x => window.renderAt(x), i / FPS);
      const buf = await page.screenshot({ type: 'jpeg', quality: 94 });
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
      if (i % 90 === 0) console.log(`frame ${i}/${n1}`);
    }
    ff.stdin.end();
    await new Promise(r => ff.on('close', r));
  }
  await browser.close();
})();
