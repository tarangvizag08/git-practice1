// node highway/render.js WORKDIR stills|render   (WORKDIR holds scenes.json, a.wav and node_modules/three)
const fs = require('fs'), path = require('path'), http = require('http'), { spawn, execFileSync } = require('child_process');
const { chromium } = require('playwright');
const work = process.argv[2], mode = process.argv[3], here = __dirname;
const scenes = JSON.parse(fs.readFileSync(work + '/scenes.json'));
const types = { '.html': 'text/html', '.js': 'text/javascript', '.ttf': 'font/ttf' };
const server = http.createServer((q, r) => {
  const u = q.url === '/' ? '/index.html' : q.url;
  const f = u.startsWith('/node_modules/') ? path.join(work, u) : u === '/Poppins-Bold.ttf' ? '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf' : path.join(here, u);
  if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r);
});
(async () => {
  await new Promise(res => server.listen(0, '127.0.0.1', res));
  const browser = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const page = await browser.newPage(); page.on('pageerror', e => { console.error('PAGE', e.message); process.exit(1); });
  page.on('console', m => m.type() === 'error' && console.error('CONSOLE', m.text()));
  await page.goto(`http://127.0.0.1:${server.address().port}/`); await page.waitForFunction('window.ready');
  await page.evaluate(s => window.init(s), scenes);
  const only = process.argv[4];
  if (mode === 'stills') {
    for (let k = 0; k < scenes.length; k++) {
      if (only && !only.split(',').includes(scenes[k].name)) continue;
      const t0 = Date.now(), b = await page.evaluate(([k, i]) => window.renderFrame(k, i), [k, Math.floor(scenes[k].n * .8)]);
      fs.writeFileSync(`${work}/still${k}.jpg`, Buffer.from(b, 'base64')); console.log(scenes[k].name, Date.now() - t0, 'ms');
    }
  } else {
    const list = [];
    for (let k = 0; k < scenes.length; k++) {
      const file = `${work}/s${k}.mp4`; list.push(`file '${file}'`); if (fs.existsSync(file)) continue;
      const tmp = `${work}/s${k}.tmp.mp4`;
      const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-', '-vf', 'scale=in_range=full:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', tmp], { stdio: ['pipe', 'inherit', 'inherit'] });
      for (let i = 0; i < scenes[k].n; i++) {
        const b = await page.evaluate(([k, i]) => window.renderFrame(k, i), [k, i]);
        if (!ff.stdin.write(Buffer.from(b, 'base64'))) await new Promise(r => ff.stdin.once('drain', r));
      }
      ff.stdin.end(); const code = await new Promise(r => ff.on('close', r)); if (code) throw new Error('ffmpeg ' + code);
      fs.renameSync(tmp, file); console.log('done', scenes[k].name);
    }
    fs.writeFileSync(work + '/list.txt', list.join('\n'));
    execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', work + '/list.txt', '-i', work + '/a.wav', '-c:v', 'copy', '-af', 'loudnorm=I=-14:TP=-1.5', '-ar', '48000', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', 'Highway_Physics_Short.mp4'], { stdio: 'inherit' });
    console.log('OK');
  }
  await browser.close(); server.close();
})().catch(e => { console.error(e); process.exit(1); });
