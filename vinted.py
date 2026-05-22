from playwright.async_api import async_playwright

playwright_instance = None
browser = None
page = None


async def init_browser():

    global playwright_instance
    global browser
    global page

    if browser:
        return

    playwright_instance = await async_playwright().start()

    browser = await playwright_instance.chromium.launch(
        headless=True
    )

    page = await browser.new_page()


async def get_items(url):

    global page

    await init_browser()

    items = []

    try:

        await page.goto(
            url,
            wait_until="domcontentloaded",
            timeout=60000
        )

        await page.wait_for_timeout(5000)

        cards = await page.query_selector_all(
            'a[href*="/items/"]'
        )

        print("CARDS:", len(cards))

        added = set()

        for card in cards:

            try:

                href = await card.get_attribute(
                    "href"
                )

                if not href:
                    continue

                if "/items/" not in href:
                    continue

                item_id = (
                    href
                    .split("/items/")[1]
                    .split("-")[0]
                )

                if item_id in added:
                    continue

                added.add(item_id)

                full_url = href

                if href.startswith("/"):
                    full_url = (
                        "https://www.vinted.fr"
                        + href
                    )

                title = await card.inner_text()

                if not title.strip():
                    title = "Vinted Item"

                items.append({
                    "id": item_id,
                    "title": title[:200],
                    "url": full_url
                })

            except Exception as e:

                print("ITEM ERROR:", e)

    except Exception as e:

        print("GET ITEMS ERROR:", e)

    return items