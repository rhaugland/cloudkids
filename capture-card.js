const pw = require('playwright-core');
const chromium = pw.chromium;
const path = require('path');

(async () => {
  const chromiumPath = '/Users/ryanhaugland/Library/Caches/ms-playwright/chromium_headless_shell-1260/chrome-headless-shell-mac-x64/chrome-headless-shell';
  const browser = await chromium.launch({ executablePath: chromiumPath });
  const page = await browser.newPage();
  await page.setViewportSize({ width: 1200, height: 675 });

  const filePath = path.resolve(__dirname, 'process-card.html');
  await page.goto('file://' + filePath);
  await page.waitForTimeout(2500); // let fonts load

  await page.screenshot({
    path: './cloud-kids-process-card.png',
    fullPage: false,
  });

  // Also export as PDF
  await page.pdf({
    path: './cloud-kids-process-card.pdf',
    width: '1200px',
    height: '675px',
    printBackground: true,
  });

  await browser.close();
  console.log('Done — cloud-kids-process-card.png + .pdf saved');
})();
