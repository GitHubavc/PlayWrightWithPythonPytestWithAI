import argparse
import asyncio
import html
import json

from playwright.async_api import async_playwright


API_URL = "https://jsonplaceholder.typicode.com"


async def run_api_flow(headed: bool) -> None:
    flow_results: list[dict[str, object]] = []

    async with async_playwright() as playwright:
        api = await playwright.request.new_context(base_url=API_URL)
        try:
            get_response = await api.get("/posts/1")
            assert get_response.status == 200, f"GET failed: {get_response.status}"
            post = await get_response.json()
            assert post["id"] == 1
            flow_results.append({"step": "GET /posts/1", "status": get_response.status, "data": post})

            create_response = await api.post(
                "/posts",
                data={"title": "Async Playwright", "body": "Created by API", "userId": 1},
            )
            assert create_response.status == 201, f"POST failed: {create_response.status}"
            created_post = await create_response.json()
            assert created_post["title"] == "Async Playwright"
            flow_results.append(
                {"step": "POST /posts", "status": create_response.status, "data": created_post}
            )

            update_response = await api.put(
                f"/posts/{post['id']}",
                data={"id": post["id"], "title": "Updated by async API", "body": "Updated", "userId": 1},
            )
            assert update_response.status == 200, f"PUT failed: {update_response.status}"
            updated_post = await update_response.json()
            assert updated_post["title"] == "Updated by async API"
            flow_results.append(
                {"step": "PUT /posts/1", "status": update_response.status, "data": updated_post}
            )

            delete_response = await api.delete(f"/posts/{post['id']}")
            assert delete_response.status == 200, f"DELETE failed: {delete_response.status}"
            flow_results.append(
                {"step": "DELETE /posts/1", "status": delete_response.status, "data": "Deleted"}
            )
        finally:
            await api.dispose()

        browser = await playwright.chromium.launch(headless=not headed)
        try:
            page = await browser.new_page()
            result_rows = "".join(
                "<tr>"
                f"<td>{html.escape(str(result['step']))}</td>"
                f"<td>{result['status']}</td>"
                f"<td><pre>{html.escape(json.dumps(result['data'], indent=2))}</pre></td>"
                "</tr>"
                for result in flow_results
            )
            await page.set_content(
                "<!doctype html><html><head><title>Async Playwright API Flow</title>"
                "<style>body{font:16px sans-serif;margin:2rem}table{border-collapse:collapse}"
                "td,th{border:1px solid #bbb;padding:.6rem;text-align:left}"
                "pre{white-space:pre-wrap;margin:0}</style></head><body>"
                "<h1>Async Playwright API flow</h1>"
                "<p>All API assertions passed.</p>"
                f"<table><thead><tr><th>Request</th><th>Status</th><th>Response</th></tr></thead>"
                f"<tbody>{result_rows}</tbody></table></body></html>"
            )
            print("Async API flow passed: GET, POST, PUT, DELETE")
            if headed:
                print("Showing results in Chromium for 10 seconds...")
                await page.wait_for_timeout(10_000)
        finally:
            await browser.close()


def main() -> None:
    parser = argparse.ArgumentParser(description="Run an async Playwright API CRUD example.")
    parser.add_argument(
        "--headed",
        action="store_true",
        help="Show the API flow results in a visible Chromium window.",
    )
    args = parser.parse_args()
    asyncio.run(run_api_flow(headed=args.headed))


if __name__ == "__main__":
    main()
