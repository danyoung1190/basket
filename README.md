# Virtual Trolley

A shopping list with a tab for each shop. It works with no signal, has no ads, and lists can be shared live with family. Nobody needs an account.

Live at **https://list-sharing.web.app**

## Using it

- **Add**: type in the box at the top. About 2,400 UK groceries are built in, and spelling mistakes are fine ("origano" finds Oregano). Things you've added before rank first. Add a quantity with "Chicken x4" or "4x chicken".
- **Shops**: tap **+ Add** at the end of the tabs. Supermarkets start with 24 aisles in walking order (Fruit & veg, Bakery, Meat & poultry, Fish & seafood, Dairy & eggs, Cheese, Chilled & deli, Frozen, Herbs & spices, Pasta, rice & grains, Tins & jars, Sauces & condiments, Baking, Breakfast & spreads, Tea & coffee, World foods, Snacks & sweets, Soft drinks, Beer, wine & spirits, Household, Toiletries & beauty, Health & medicine, Baby, Pets). Items file themselves into the right aisle. Any other shop, and every shared list, gets aisles on its own as things are added. The List tab groups by aisle too. Empty aisles stay hidden, and an aisle you delete stays deleted. To delete an aisle, open the shop's settings and slide it to the left, then tap Delete.
- **Move things around**: hold an item to send it to another shop, change its aisle or quantity, rename it or remove it. Hold the handle on the right for a moment, then drag to reorder. Whatever you change is remembered next time.
- **Pick an aisle by searching**: in an item's sheet, type in **Find a section**. It searches by aisle name, by what's in it ("cereal" finds Breakfast & spreads) and by product ("weetabix" finds it too), and offers aisles the shop hasn't got yet. Enter picks the top match. If nothing fits, the last button makes a new section with that name. Sections belong to one shop: on a shared list everyone on it gets them, on a private shop only your phone does.
- **Scan a barcode**: tap the barcode button next to the add box and point the camera at a packet or jar. The app looks it up (Open Food Facts), offers a plain name like "Baked beans", and remembers that barcode, so next time it's instant and works with no signal. A second jar of the same thing makes it ×2. Keep scanning to add a cupboard's worth.
- **Tick off**: tap an item and it drops into the trolley at the bottom of the screen. "Milk ×10" puts ten in, and the trolley count shows how many things are in it. Swipe up on the trolley (or tap it) to see what's in it. Tap anything you put back to return it to the list. **Empty the trolley** clears it when you've finished. It needs two taps, and there's an Undo.
- **Tabs at the top**: Settings > **Tabs at the top**, or long-press the List tab. Switch any tab off, including List and Meals, and reorder the rest. When anything is hidden, a small **“N hidden”** pill at the end of the tabs takes you straight back to the switches. Hidden shops keep their items and still appear when you hold an item to send it somewhere.
- **Due again**: after something has been bought twice, the app learns how often you buy it and suggests it when it's due.
- **Older shops**: a shop made before version 2.0 shows **Update to the new aisles** in its ••• menu. Items you filed yourself stay where they are.
- **Undo**: every move, removal or clear has an Undo button for 6 seconds. Settings > Recently removed has the rest.

## Sharing a list

- **Create**: **+ Add** > **New shared list**. Shared tabs show a small cloud.
- **Share a list you already have**: open it and tap the Share button (or its settings), then **Share this list live**. It keeps its tab, items and aisles, and gets a code to share.
- **Share it**: open the list, tap **•••** > **Share code**. It shows a QR code and a code like `TRLY-7K2M-Q9RD-4XNP-W8TA`.
- **Join, in the same room**: on the other phone, **+ Add** > **Join a shared list** > **Scan their code**. Scan from inside the app, not with the Camera app, because iPhone opens Camera links in Safari.
- **Join from a message**: the **Send** button writes a message containing the code. The other person copies the whole message, then taps **+ Add** > **Join a shared list** > **Paste a code**.

On shared lists, things other people added show their name in small grey letters, and anything added on another phone since you last opened the app has a small **New** tag. Your name is set from the prompt at the top of a shared list, or in Settings.

Changes appear on the other phones within a second or two. With no signal, changes wait and send later.

## Meal plan

The **Meals** tab (first along the top) shows the week. It starts on Monday unless you change it to Saturday or Sunday (the link at the bottom of the Meals tab, or Settings > Meals); everyone on the meal plan sees the same. Tap **+ Add** on a day, name the meal, say who it's for (Everyone, Us or Kids), and add the recipe screenshots.

**Sharing the meal plan** is separate from the shopping lists. Tap **Share the meal plan** at the top of the Meals tab to get its own code and QR. The other phone joins the usual way (+ Add, Join a shared list), and the app knows it's a meal plan. People on your shopping lists don't see meals unless they have this code.

To get the ingredients onto the shopping list, open the meal and tap **Ingredients to list**. The app reads the screenshots itself, on the phone, and goes straight to a checklist; the text is saved on the meal so the other phone doesn't need to read it again. The reader (about 7 MB) downloads the first time it's used and then works with no signal. If it can't read something, **Change the recipe text** lets you fix or paste it. An ingredients list works best, but the method alone is enough because the app picks out the foods it mentions. Untick what you've got (salt, pepper and oil start unticked, and the app learns your cupboard), pick a shop, and add. **Ingredients for the week** does every meal at once and merges duplicates.

Old weeks are kept for good: use the arrows to look back, or **Recipes you've had** to search every meal, see what you haven't had for a while, and plan one again. **Plan again** on any meal copies it, screenshots and ingredients included, to a day this week or next. The tab can be hidden in Settings > Tabs at the top.

## Moving lists to another phone, or from the old address

The old address (danyoung1190.github.io/basket) shows **Virtual Trolley has a new home** with a **Move my lists** button. Moving takes about a minute:

1. In the old app, tap **Move my lists**. It copies a code like `MOVE-XXXX-XXXX-XXXX-XXXX`.
2. Open **list-sharing.web.app** in Safari and add it to your Home Screen (Share > Add to Home Screen).
3. Open the new app. On the welcome screen choose **Moving from another phone or the old app**, then tap **Paste**.

Everything comes across: private shops, hidden tabs, history and shared lists. The same thing works between two phones (Settings > Send my lists, then Settings > Bring lists on the other phone). A code works once and lasts 7 days.

## Setup (already done, kept here for reference)

**Hosting.** Every commit to `main` deploys to Firebase Hosting through `.github/workflows/deploy.yml`, using the repository secret `FIREBASE_SERVICE_ACCOUNT` (a private key from Firebase > Project settings > Service accounts). The site name is set in `firebase.json`. GitHub Pages still serves the old address from the same files, and that's what shows the "new home" banner.

**Firebase.** Project `shopping-list-8c011`, with Anonymous sign-in enabled and the Firestore rules from `firestore.rules` pasted into Firestore > Rules > Publish. The rules need the `transfers` section for moving lists. `firebase-config.js` holds the web app config. Those values identify the project and are not secret.

**Releasing a change.** Edit the files, change `CACHE` in `sw.js` (for example `trolley-v13`), and commit. Phones pick up the new version the next time the app opens with signal, sometimes after closing and reopening it once. Settings shows the version number at the bottom.

## Christmas

From 1 December to 6 January the app dresses up by itself: a tinsel garland with twinkling fairy lights and baubles under the header, light snow in the header, and a Santa hat, holly and fairy lights on the trolley. Settings, Christmas decorations turns it off (per phone). Phones set to reduce motion get the decorations without the twinkling or snow. Christmas food (puddings, yule logs, crackers, turkey foil and so on) files into the right aisles all year.

While the decorations are up, a countdown sits under the shop name ("15 sleeps till Christmas", then Christmas Eve, Christmas Day, Boxing Day, New Year's Eve and New Year's Day). Christmas food has its own drawings in the trolley: turkey with paper frills, Christmas pudding, crackers, mince pies, chocolate coins, candy canes, gingerbread men, yule log, Christmas cake, pigs in blankets, a sprout stalk, tinsel and fairy lights.

## That's everything!

Ticking off the last thing on a list sets off a burst over the trolley and "That's everything!": snow and gold sparkles while the Christmas decorations are up, confetti the rest of the year. Phones set to reduce motion get the words only.

## Backups

- **Automatic, once a day.** A few seconds after the app opens with signal, each phone saves a full copy of everything (every list, shared or not, meals, history, saved barcodes) to Firebase at `lists/{backupId}`, apart from any shared list. Copies kept: one a day for 14 days, then one a week for 12 weeks, and never fewer than the newest 5. Recipe screenshots are copied once each and kept. No setup needed: it uses the same Firestore rules as sharing.
- **Go back to an earlier day**: Settings. Anything removed since that day comes back; shared lists and the meal plan keep whatever the other person added since. Undo works straight after.
- **Recovery code** (`SAVE-XXXX-XXXX-XXXX-XXXX`): Settings. Keep it in Notes or a message to yourself. On a new phone: Settings (or the welcome screen), Restore from a recovery code. Anyone with the code can read the lists, like a share code.
- **Backup file**: Settings, Save a backup file. Now includes recipe screenshots. Keep it in iCloud Drive as a copy outside Firebase.
- A red dot on Settings means no automatic backup has worked for 3 days (or no file saved for 30).

## Tests

`tests/` holds the automated checks (Playwright, Python) and a small stand-in for Firebase so they run without touching the real database. To run them on a computer: `pip install playwright && playwright install chromium`, then from the repo folder start `python3 -m http.server 8765` and `python3 tests/fakefb/server.py`, and run any `python3 tests/test_*.py`.

## Credits

- Screenshot reading: [Tesseract.js](https://github.com/naptha/tesseract.js) (Apache-2.0), in `ocr/v5`.
- QR codes: qrcode-generator (MIT). QR scanning: jsQR (Apache-2.0). Barcode scanning: ZXing (Apache-2.0), in `vendor/`.
- Product names: [Open Food Facts](https://world.openfoodfacts.org) (open data, ODbL).

## Things to know

- **Private lists live on the phone.** Deleting the Home Screen icon deletes them. Back up now and then (Settings > Back up now), or use a move code.
- **Each web address keeps its own storage on iPhone**, so changing the address later means moving lists again.
