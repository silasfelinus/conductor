// Render promo-1080x1350.html to superfamous-promo-1080x1350.webp (all art is local in this folder).
//   node render-promo.mjs   (needs playwright resolvable, e.g. NODE_PATH=$(npm root -g))
import { createRequire } from 'node:module'
import { dirname, join } from 'node:path'
import { fileURLToPath } from 'node:url'
import { execFileSync } from 'node:child_process'

const require = createRequire(import.meta.url)
const { chromium } = require('playwright')
const here = dirname(fileURLToPath(import.meta.url))
const browser = await chromium.launch()
const page = await browser.newPage({ viewport: { width: 1080, height: 1350 } })
await page.goto('file://' + join(here, 'promo-1080x1350.html'))
await page.waitForLoadState('networkidle')
const png = join(here, 'superfamous-promo-1080x1350.png')
await page.screenshot({ path: png })
await browser.close()
execFileSync('python3', ['-c', `from PIL import Image; import os; Image.open('${png}').save('${png.replace('.png', '.webp')}', quality=90); os.remove('${png}')`])
