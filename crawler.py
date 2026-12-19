
from playwright.sync_api import sync_playwright


class AuditCrawler:

    def __init__(self):
        self.session_cart = []

    def crawl_page(self, url):

        print("\nStarting website crawler...")

        with sync_playwright() as p:

            browser = p.chromium.launch(headless=True)

            try:
                page = browser.new_page()

                page.goto(
                    url,
                    wait_until="domcontentloaded",
                    timeout=30000
                )

                page.wait_for_timeout(2000)

                # Capture complete HTML
                html = page.content()

                # Capture DOM attributes and CSS visibility
                dom_data = page.locator("*").evaluate_all("""
                    elements => elements.map(element => {

                        const style = getComputedStyle(element);
                        const rect = element.getBoundingClientRect();

                        const attributes = {};

                        for (const attr of element.attributes) {
                            attributes[attr.name] = attr.value;
                        }

                        const hiddenReasons = [];

                        // Check this element and its ancestors
                        let current = element;

                        while (current && current.nodeType === 1) {

                            const currentStyle = getComputedStyle(current);

                            if (current.hasAttribute("hidden")) {
                                hiddenReasons.push("hidden attribute");
                            }

                            if (current.getAttribute("aria-hidden") === "true") {
                                hiddenReasons.push("aria-hidden=true");
                            }

                            if (currentStyle.display === "none") {
                                hiddenReasons.push("display:none");
                            }

                            if (
                                currentStyle.visibility === "hidden" ||
                                currentStyle.visibility === "collapse"
                            ) {
                                hiddenReasons.push(
                                    "visibility:" + currentStyle.visibility
                                );
                            }

                            if (parseFloat(currentStyle.opacity) <= 0.01) {
                                hiddenReasons.push("opacity near zero");
                            }

                            current = current.parentElement;
                        }

                        if (rect.width === 0 || rect.height === 0) {
                            hiddenReasons.push("zero dimensions");
                        }

                        const uniqueReasons = [...new Set(hiddenReasons)];

                        return {

                            tag: element.tagName,

                            id: element.id,

                            class: element.className,

                            text: (element.innerText || "")
                                .trim()
                                .slice(0, 500),

                            attributes: attributes,

                            css: {
                                display: style.display,
                                visibility: style.visibility,
                                opacity: style.opacity,
                                position: style.position
                            },

                            dimensions: {
                                width: rect.width,
                                height: rect.height
                            },

                            visible: uniqueReasons.length === 0,

                            hidden_reason: uniqueReasons

                        };

                    })
                """)

                # Separate visible and hidden elements
                hidden_elements = [
                    item for item in dom_data
                    if not item["visible"]
                ]

                visible_elements = [
                    item for item in dom_data
                    if item["visible"]
                ]

            finally:
                browser.close()

        print("Website crawling completed!")

        print("Total DOM elements:", len(dom_data))

        print("Visible elements:", len(visible_elements))

        print("Hidden elements:", len(hidden_elements))

        return {

            "url": url,

            "html": html,

            "dom_data": dom_data,

            "visible_elements": visible_elements,

            "hidden_elements": hidden_elements

        }
