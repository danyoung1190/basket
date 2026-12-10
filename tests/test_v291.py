"""2.9.1: Christmas countdown, Christmas food drawn in the trolley, and a celebration when the last thing is ticked (all year)."""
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

def open_at(p, b, when, items, done_all_but=1, **kw):
    ctx = b.new_context(**p.devices['iPhone 13'], service_workers='block', **kw)
    ctx.route('**/firebase-config.js', lambda r, q: r.fulfill(status=200, content_type='application/javascript', body='window.BASKET_FIREBASE = {};'))
    pg = ctx.new_page(); pg.on('pageerror', lambda e: errors.append(str(e)))
    pg.clock.set_fixed_time(when)
    pg.goto(URL); pg.evaluate('localStorage.clear()'); pg.reload(); pg.wait_for_timeout(500)
    pg.evaluate("""([names, keep]) => { if (sheetCtx) closeSheet(); state.welcomed = true; state.trolleyHinted = true; addShop('Tesco'); state.tab = state.shops.find(s=>s.name==='Tesco').id;
      names.forEach(n => addItem(n, {quiet:true})); state.items.slice(keep).forEach(i => { i.done = true; i.doneAt = Date.now(); }); save(); render(); document.activeElement.blur(); }""", [items, done_all_but])
    pg.wait_for_timeout(400)
    return ctx, pg
tick_first = lambda pg: (pg.locator('.row.item:not(.done) .check').first.click(), pg.wait_for_timeout(700))

with sync_playwright() as p:
    b = p.chromium.launch()
    # ---- countdown wording ----
    ctx, A = open_at(p, b, dt.datetime(2026, 12, 10, 18), ['Milk'])
    words = A.evaluate("""() => [[2026,11,1],[2026,11,10],[2026,11,23],[2026,11,24],[2026,11,25],[2026,11,26],[2026,11,27],[2026,11,31],[2027,0,1],[2027,0,2]].map(([y,m,d]) => countdownText(new Date(y, m, d, 12)))""")
    want = ['24 sleeps till Christmas', '15 sleeps till Christmas', '2 sleeps till Christmas', 'Christmas Eve! 1 more sleep', 'Happy Christmas!', 'Happy Boxing Day', '', "Happy New Year's Eve", 'Happy New Year!', '']
    check('Countdown wording for each day', words == want, words)
    check('Countdown shows as a tag on the garland', A.is_visible('#countdown') and '15 sleeps till Christmas' in A.inner_text('#countdown'))
    tag = A.evaluate("document.querySelector('#countdown').getBoundingClientRect().bottom"); box = A.evaluate("document.querySelector('#addInput').getBoundingClientRect().top")
    check('Tag clear of the add box', tag <= box - 2, (tag, box))
    check('Header stays compact with the tag', A.evaluate("document.querySelector('#band').getBoundingClientRect().height") < 120)
    A.evaluate("openSettings()"); A.wait_for_timeout(300); A.click('#sheet [data-act="xmasToggle"]'); A.wait_for_timeout(200)
    check('Countdown goes with the decorations', not A.is_visible('#countdown'))
    ctx.close()
    ctx, A = open_at(p, b, dt.datetime(2027, 6, 10, 18), ['Milk'])
    check('No countdown in June', not A.is_visible('#countdown'))
    ctx.close()

    # ---- drawings ----
    ctx, A = open_at(p, b, dt.datetime(2026, 12, 10, 18), ['Milk'])
    pairs = {'Turkey crown':'turkey', 'Turkey':'turkey', 'Christmas pudding':'pudding', 'Christmas crackers':'cracker', 'Mince pies':'mincebox', 'Chocolate coins':'coins',
             'Candy canes':'candycane', 'Gingerbread men':'gingerman', 'Lebkuchen':'gingerman', 'Yule log':'yulelog', 'Christmas cake':'xmascake', 'Pigs in blankets':'pigsblankets',
             'Brussels sprouts':'sprouts', 'Sprouts':'sprouts', 'Tinsel':'tinsel', 'Fairy lights':'fairylights', 'Brandy butter':'tub', 'After eights':'box', 'Eggnog':'bottle',
             'Turkey foil':'box', 'Turkey mince':'chicken', 'Bean sprouts':None}
    got = A.evaluate("""names => Object.fromEntries(names.map(n => { const hit = BY_NAME_RE.find(([re]) => re.test(fold(n))); const k = hit ? (Object.entries(D).find(([, v]) => v === hit[1]) || ['?'])[0] : null; return [n, k]; }))""", list(pairs))
    wrong = {k: v for k, v in got.items() if (pairs[k] is not None and v != pairs[k]) or (pairs[k] is None and v == 'sprouts')}
    check('Each Christmas item gets its own drawing (and look-alikes do not)', not wrong, wrong)
    bad = A.evaluate("""() => ['Puff pastry','Tin foil','After eights','Cake mix','Turkey foil'].filter(n => /fill="\\d+"/.test(packageSvg({ id:'z', name:n }, 50, null, 0)))""")
    check('Box labels are a colour, not a number (black label bug)', not bad, bad)
    ctx.close()

    # ---- celebration ----
    ctx, A = open_at(p, b, dt.datetime(2026, 12, 10, 18), ['Turkey crown', 'Mince pies', 'Milk'], done_all_but=2)
    tick_first(A)
    check('Ticking one of two left: no celebration', A.locator('.cheer').count() == 0)
    tick_first(A)
    check('Ticking the last one: "That\'s everything!"', A.locator('.cheer').count() == 1 and "everything" in A.inner_text('.cheer'))
    check('December: snow and sparkles', A.locator('.bit.flake').count() > 5 and A.locator('.bit.star').count() > 3)
    A.screenshot(path=WORK + 'v291_cheer_dec.png')
    A.wait_for_timeout(2800)
    check('It tidies itself away', A.locator('.cheer, .bit').count() == 0)
    A.locator('.row.item.done .check').first.click() if A.locator('.row.item.done .check').count() else None
    A.evaluate("toggleDone(state.items.find(i => i.done).id)"); A.wait_for_timeout(500)
    check('Unticking: no celebration', A.locator('.cheer').count() == 0)
    ctx.close()

    ctx, A = open_at(p, b, dt.datetime(2027, 6, 10, 18), ['Bread', 'Milk'])
    tick_first(A)
    check('June: celebration with confetti, no snow', A.locator('.cheer').count() == 1 and A.locator('.bit.paper').count() > 20 and A.locator('.bit.flake').count() == 0)
    ctx.close()

    ctx, A = open_at(p, b, dt.datetime(2027, 6, 10, 18), ['Bread', 'Milk'], reduced_motion='reduce')
    tick_first(A)
    check('Reduced motion: the words, nothing flying', A.locator('.cheer').count() == 1 and A.locator('.bit').count() == 0)
    ctx.close()

    # first ever tick also finishing the list: the one-time tip waits for the celebration
    ctx, A = open_at(p, b, dt.datetime(2026, 12, 10, 18), ['Bread'], done_all_but=1)
    A.evaluate("state.trolleyHinted = false; save();")
    tick_first(A); A.wait_for_timeout(500)
    check('Tip waits while celebrating', A.locator('.cheer').count() == 1 and 'Swipe up' not in (A.inner_text('#toast') if A.locator('#toast.show').count() else ''))
    A.wait_for_timeout(2600)
    check('Then the tip shows', 'Swipe up' in A.inner_text('#toast'))
    ctx.close()
    check('No errors', not errors, errors)
    b.close()
print('Failed:', [n for n, ok in results if not ok])
