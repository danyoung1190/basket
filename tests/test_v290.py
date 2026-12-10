"""2.9.0: Christmas. On from 1 Dec to 6 Jan, an off switch, still for reduced motion, Christmas food in the right aisles."""
import os as _os, tempfile as _tf, datetime as dt
TESTS = _os.path.dirname(_os.path.abspath(__file__)) + '/'
WORK = _tf.gettempdir() + '/trolley-tests/'
_os.makedirs(WORK, exist_ok=True)
from playwright.sync_api import sync_playwright
exec(open(TESTS + 'test_v15.py').read().split('\nwith sync_playwright()')[0])
_check = check
def check(name, cond, info=None):
    if not cond and info is not None: print('   got', info)
    _check(name, cond)

def open_at(p, b, when, **kw):
    ctx = b.new_context(**p.devices['iPhone 13'], service_workers='block', **kw)
    ctx.route('**/firebase-config.js', lambda r, q: r.fulfill(status=200, content_type='application/javascript', body='window.BASKET_FIREBASE = {};'))
    pg = ctx.new_page(); pg.on('pageerror', lambda e: errors.append(str(e)))
    pg.clock.set_fixed_time(when)
    pg.goto(URL); pg.evaluate('localStorage.clear()'); pg.reload(); pg.wait_for_timeout(500)
    pg.evaluate("() => { if (sheetCtx) closeSheet(); state.welcomed = true; addShop('Tesco'); state.tab = state.shops.find(s=>s.name==='Tesco').id; ['Milk','Bread'].forEach(n => addItem(n, {quiet:true})); state.items[0].done = true; save(); render(); }")
    pg.wait_for_timeout(300)
    return ctx, pg
on = lambda pg: pg.evaluate("document.body.classList.contains('xmas')")
hat = lambda pg: pg.evaluate("dock.querySelector('svg.trolley').innerHTML.includes('#D7312E')")

with sync_playwright() as p:
    b = p.chromium.launch()
    for label, when, want in [('1 Dec', dt.datetime(2026, 12, 1, 8), True), ('Christmas Day', dt.datetime(2026, 12, 25, 9), True),
                              ('6 Jan', dt.datetime(2027, 1, 6, 20), True), ('7 Jan', dt.datetime(2027, 1, 7, 8), False), ('30 Nov', dt.datetime(2026, 11, 30, 20), False),
                              ('July', dt.datetime(2027, 7, 1, 12), False)]:
        ctx, A = open_at(p, b, when)
        check(f'{label}: decorations {"on" if want else "off"}', on(A) == want and hat(A) == want)
        A.evaluate("openSettings()"); A.wait_for_timeout(300)
        check(f'{label}: Settings switch {"shown" if want else "hidden"}', (A.locator('#sheet [data-act="xmasToggle"]').count() == 1) == want)
        ctx.close()

    ctx, A = open_at(p, b, dt.datetime(2026, 12, 10, 18))
    bulbs = A.locator('#garland .bulb').count()
    check('Garland has fairy lights', bulbs >= 10, bulbs)
    check('Garland has baubles and tinsel', A.locator('#garland circle[r="6.5"]').count() >= 2 and A.locator('#garland path').count() >= 5)
    check('Snow is falling in the header', A.locator('#snow .flake').count() == 22)
    check('Trolley has lights and holly', A.locator('svg.trolley .bulb').count() >= 8 and A.evaluate("dock.querySelector('svg.trolley').innerHTML.includes('#2E7D3B')"))
    gw = A.evaluate("+document.querySelector('#garland svg').getAttribute('width')"); bw = A.evaluate("Math.round(document.querySelector('#band').getBoundingClientRect().width)")
    check('Garland spans the header', gw == bw, (gw, bw))
    low = A.evaluate("Math.max(...[...document.querySelectorAll('#garland .bulb')].map(e => e.getBoundingClientRect().bottom))")
    top = A.evaluate("document.querySelector('#addInput').getBoundingClientRect().top")
    check('Lights hang clear of the add box', low <= top - 4, (low, top))
    check('Lights never block taps', A.evaluate("getComputedStyle(document.querySelector('#garland')).pointerEvents") == 'none')
    A.screenshot(path=WORK + 'v290_light.png')
    # off, and it stays off
    A.evaluate("openSettings()"); A.wait_for_timeout(300)
    A.click('#sheet [data-act="xmasToggle"]'); A.wait_for_timeout(200)
    check('Switch turns it off at once', not on(A) and not hat(A) and A.locator('#garland .bulb').count() == 0 and A.get_attribute('#sheet [data-act="xmasToggle"]', 'aria-checked') == 'false')
    A.reload(); A.wait_for_timeout(500)
    check('Stays off after reopening', not on(A))
    A.evaluate("openSettings()"); A.wait_for_timeout(300)
    A.click('#sheet [data-act="xmasToggle"]'); A.wait_for_timeout(200)
    check('And back on', on(A) and A.locator('#garland .bulb').count() >= 10)
    A.evaluate("closeSheet()"); A.wait_for_timeout(300)
    A.set_viewport_size({'width': 320, 'height': 640}); A.wait_for_timeout(300)
    check('Redrawn to fit a smaller phone', A.evaluate("+document.querySelector('#garland svg').getAttribute('width')") == 320)
    ctx.close()

    ctx, A = open_at(p, b, dt.datetime(2026, 12, 10, 18), reduced_motion='reduce', color_scheme='dark')
    check('Reduced motion: no snow', A.evaluate("getComputedStyle(document.querySelector('#snow')).display") == 'none')
    check('Reduced motion: lights still, but there', A.locator('#garland .bulb').count() >= 10 and A.evaluate("getComputedStyle(document.querySelector('#garland .bulb .glow')).animationName") == 'none')
    A.screenshot(path=WORK + 'v290_dark.png')
    want = {'Christmas pudding':'Bakery', 'Yule log':'Bakery', 'After eights':'Snacks & sweets', 'Christmas crackers':'Household', 'Turkey foil':'Household',
            'Brandy cream':'Dairy & eggs', 'Goose fat':'Tins & jars', 'Prawn ring':'Fish & seafood', 'Tinsel':'Household', 'Fairy lights':'Household',
            'Pigs in blankets':'Meat & poultry', 'Mince pies':'Bakery', 'Eggnog':'Beer, wine & spirits', 'Vol au vents':'Frozen', 'Turkey crown':'Meat & poultry'}
    got = A.evaluate("names => Object.fromEntries(names.map(n => [n, categoryFor(n)]))", list(want))
    wrong = {k: v for k, v in got.items() if v != want[k]}
    check('Christmas food goes in the right aisles', not wrong, wrong)
    ctx.close()
    check('No errors', not errors, errors)
    b.close()
print('Failed:', [n for n, ok in results if not ok])
