from __future__ import annotations
from typing import Any, Dict, List
from playwright.async_api import async_playwright

async def run_browser_playwright(params: Dict[str, Any], log):
    start_url = params.get("start_url", "about:blank")
    actions: List[Dict[str, Any]] = params.get("actions", [])
    headless = params.get("headless", True)
    browser_name = params.get("browser", "chromium")

    async with async_playwright() as p:
        browser = await getattr(p, browser_name).launch(headless=headless)
        context = await browser.new_context()
        page = await context.new_page()

        if start_url and start_url != "about:blank":
            await page.goto(start_url, wait_until="domcontentloaded")
            log("info", "browser.goto", {"url": start_url})

        for i, act in enumerate(actions, 1):
            t = act.get("type")
            if t == "goto":
                url = act["url"]
                await page.goto(url, wait_until=act.get("wait_until", "domcontentloaded"))
                log("info", "browser.goto", {"url": url})
            elif t == "fill":
                await page.fill(act["selector"], act["value"])
                log("info", "browser.fill", {"selector": act["selector"]})
            elif t == "click":
                await page.click(act["selector"])
                log("info", "browser.click", {"selector": act["selector"]})
            elif t == "wait_for":
                await page.wait_for_selector(act["selector"], timeout=act.get("timeout_ms", 10000))
                log("info", "browser.wait_for", {"selector": act["selector"]})
            elif t == "screenshot":
                path = act.get("path", f"./screenshot_{i}.png")
                await page.screenshot(path=path, full_page=True)
                log("info", "browser.screenshot", {"path": path})
            else:
                raise ValueError(f"Unknown action type: {t}")

        await context.close()
        await browser.close()

    return {"ok": True}
