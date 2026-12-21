#!/usr/bin/env node
// Paired images plus an optional single-click journey, on isolated local pages.
const fs = require('node:fs')
const path = require('node:path')
const {pathToFileURL} = require('node:url')
const {createRequire} = require('node:module')
const local = createRequire(path.resolve('package.json'))

function pageURL(input) {
  if (fs.existsSync(input)) return pathToFileURL(path.resolve(input)).href
  const url = new URL(input)
  if (!['http:', 'https:'].includes(url.protocol) ||
      !['127.0.0.1', 'localhost', '[::1]'].includes(url.hostname) ||
      url.username || url.password) throw Error('Use local files or loopback pages')
  return url.href
}

async function capture(browser, url, name, theme, dir, button, feedback) {
  const size = {width: 960, height: 600}
  const record = feedback && name === 'after' && theme === 'light'
  const context = await browser.newContext({
    colorScheme: theme, viewport: size,
    ...(record && {recordVideo: {dir, size}})
  })
  let video
  try {
    const page = await context.newPage()
    page.setDefaultTimeout(5000)
    const response = await page.goto(url)
    if (response && !response.ok()) throw Error('Page returned HTTP ' + response.status())
    const target = button && page.getByRole('button', {name:button, exact:true})
    if (target) await target.waitFor({state:'visible'})
    await page.evaluate(() => document.fonts.ready)
    await page.screenshot({path:path.join(dir, name + '-' + theme + '.png'), animations:'disabled'})
    if (record) {
      video = page.video()
      const result = page.getByText(feedback, {exact:true})
      if (await result.isVisible()) throw Error('Already visible before click: ' + feedback)
      await target.hover()
      await page.waitForTimeout(700)
      await target.click({delay:200})
      await result.waitFor({state:'visible'})
      await page.waitForTimeout(1200)
    }
  } finally {
    await context.close()
  }
  if (video) fs.renameSync(await video.path(), path.join(dir, 'action.webm'))
}

function writePage(dir, button, feedback) {
  const escape = text => text.replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;')
  const pair = theme => ['Before', 'After'].map(state => {
    const file = state.toLowerCase() + '-' + theme + '.png'
    return `<figure><figcaption>${state}</figcaption>
      <a href="${file}"><img alt="Open ${state.toLowerCase()} view in ${theme} mode" src="${file}"></a></figure>`
  }).join('')
  const title = button ? `Clicking “${escape(button)}” shows “${escape(feedback)}”` : 'Screen comparison'
  const clip = button ? `<video controls playsinline preload="metadata" aria-label="${title.replaceAll('"', '&quot;')}"
    poster="after-light.png" src="action.webm"></video>
    <p>Visible feedback only. Storage and delivery are unchecked.</p>` : ''
  fs.writeFileSync(path.join(dir, 'index.html'), `<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light dark">
<title>${title}</title>
<style>
.pair{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,22rem),1fr));gap:1rem}
figure{margin:0}figcaption{margin-bottom:.5rem;font-weight:bold}
img,video{display:block;width:100%;height:auto}video,details{margin-block:1rem}summary{cursor:pointer}
</style>
<main><h1>${title}</h1><div class="pair">${pair('light')}</div>
${clip}
<details><summary>Compare in dark mode</summary><div class="pair">${pair('dark')}</div></details>
</main></html>`, {flag:'wx'})
}

async function main(args) {
  if (![3, 5].includes(args.length)) throw Error('capture.cjs BEFORE AFTER NEW_DIR [BUTTON FEEDBACK]')
  const [before, after, dir, button, feedback] = args
  const urls = {before:pageURL(before), after:pageURL(after)}
  const driver = ['playwright', 'playwright-core'].find(pkg => {
    try { local.resolve(pkg); return true } catch { return false }
  })
  if (!driver) throw Error('Need existing Playwright and Chromium. Run from the app or set NODE_PATH.')
  fs.mkdirSync(dir)
  const browser = await local(driver).chromium.launch()
  try {
    for (const theme of ['dark', 'light']) {
      for (const [name, url] of Object.entries(urls)) {
        await capture(browser, url, name, theme, dir, button, feedback)
      }
    }
  } finally {
    await browser.close()
  }
  writePage(dir, button, feedback)
  console.log('Inspect ' + path.resolve(dir, 'index.html'))
}

main(process.argv.slice(2)).catch(error => {
  console.error(error.message)
  process.exitCode = 1
})
