const pw = require('playwright-core');
const chromium = pw.chromium;
const path = require('path');

(async () => {
  const chromiumPath = '/Users/ryanhaugland/Library/Caches/ms-playwright/chromium_headless_shell-1260/chrome-headless-shell-mac-x64/chrome-headless-shell';
  const browser = await chromium.launch({ executablePath: chromiumPath });
  const page = await browser.newPage();
  await page.setViewportSize({ width: 320, height: 80 });

  const html = `<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Modak&display=swap" rel="stylesheet">
<style>
* { margin: 0; padding: 0; box-sizing: border-box; }
body {
  width: 320px; height: 80px;
  background: #ffffff;
  display: flex;
  align-items: center;
  justify-content: center;
}
.logo {
  font-family: 'Modak', serif;
  font-size: 38px; line-height: 1;
  color: #CFE8FF;
  -webkit-text-stroke: 2px #2F7BF6;
  paint-order: stroke fill;
  text-align: center; letter-spacing: 1px;
  white-space: nowrap;
}
</style>
</head>
<body>
<div class="logo">cloud kids team</div>
</body>
</html>`;

  await page.setContent(html, { waitUntil: 'networkidle' });
  await page.waitForTimeout(2000);
  await page.screenshot({ path: './email-logo-dark.png' });
  await browser.close();
  console.log('Done — email-logo-dark.png saved');

})();
