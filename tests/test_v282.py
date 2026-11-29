"""2.8.2: quantities start at 1 each shop. Buying 2 chicken last time doesn't make it 2 this time."""
import os as _os, tempfile as _tf
TESTS = _os.path.dirname(_os.path.abspath(__file__)) + '/'
WORK = _tf.gettempdir() + '/trolley-tests/'
_os.makedirs(WORK, exist_ok=True)
from playwright.sync_api import sync_playwright
exec(open(TESTS + 'test_v15.py').read().split('\nwith sync_playwright()')[0])
_check = check
def check(name, cond, info=None):
    if not cond and info is not None: print('   got', info)
    _check(name, cond)
qty = lambda pg, n: pg.evaluate(f"(state.items.find(i => i.name === '{n}') || {{}}).qty")

with sync_playwright() as p:
    b = p.chromium.launch()
    ctx, A = phone(p, b)
    A.evaluate("addShop('Tesco'); state.tab = state.shops.find(s=>s.name==='Tesco').id; save(); render();")
    add(A, 'Chicken breasts x2'); A.wait_for_timeout(200)
    check('Typed quantity used', qty(A, 'Chicken breasts') == 2)
    # bought: in the trolley
    A.evaluate("const i = state.items.find(i => i.name === 'Chicken breasts'); i.done = true; i.doneAt = Date.now(); save(); render();")
    add(A, 'chicken breasts'); A.wait_for_timeout(200)
    check('Adding again after buying 2: back as 1', qty(A, 'Chicken breasts') == 1, qty(A, 'Chicken breasts'))
    A.evaluate("const i = state.items.find(i => i.name === 'Chicken breasts'); i.done = true; save(); render();")
    add(A, 'chicken breasts x3'); A.wait_for_timeout(200)
    check('Unless she says a number', qty(A, 'Chicken breasts') == 3)
    # quantity bumped in the sheet, then bought, then the suggestion chip
    A.evaluate("const i = state.items.find(i => i.name === 'Chicken breasts'); setQty(i.id, 4); i.done = true; save(); render();")
    A.evaluate("state.items = state.items.filter(i => i.name !== 'Chicken breasts'); save(); render();")
    A.fill('#addInput', 'chick'); A.wait_for_timeout(300)
    chips = A.locator('#suggest [data-add]').all_inner_texts() if A.locator('#suggest [data-add]').count() else A.locator('[data-add]').all_inner_texts()
    check('Suggestion shows no old quantity', any(c.strip() == 'Chicken breasts' for c in chips), chips)
    A.locator('[data-add="Chicken breasts"]').first.click(); A.wait_for_timeout(200)
    check('Tapping the suggestion adds 1', qty(A, 'Chicken breasts') == 1, qty(A, 'Chicken breasts'))
    check('No errors', not errors, errors)
    b.close()
print('Failed:', [n for n, ok in results if not ok])
