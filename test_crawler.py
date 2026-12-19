
from crawler import AuditCrawler


print("======================================")
print("   HIDDEN DOM ELEMENT DETECTION TEST")
print("======================================")


# Create crawler object
crawler = AuditCrawler()


# Crawl the sample e-commerce website
website_data = crawler.crawl_page(
    "http://localhost:8000/sample_shop.html"
)


# Get DOM information
dom_data = website_data["dom_data"]
visible_elements = website_data["visible_elements"]
hidden_elements = website_data["hidden_elements"]


print("\n========== DOM VISIBILITY REPORT ==========")

print("Total DOM Elements:", len(dom_data))
print("Visible Elements:", len(visible_elements))
print("Hidden Elements:", len(hidden_elements))


print("\n========== HIDDEN ELEMENT DETAILS ==========")

hidden_fee_found = False

for element in hidden_elements:

    print("\nTag:", element["tag"])
    print("ID:", element["id"])
    print("Class:", element["class"])
    print("Text:", element["text"])
    print("CSS:", element["css"])
    print("Hidden Reasons:", element["hidden_reason"])

    if element["id"] == "hidden-fee":

        hidden_fee_found = True

        print("\nSUCCESS: HIDDEN FEE IDENTIFIED!")


print("\n========== FINAL TEST RESULT ==========")

if hidden_fee_found:

    print("Hidden fee element detected successfully.")

else:

    print("Hidden fee element was not found.")
    print("Check whether sample_shop.html contains the hidden-fee element.")


print("\n========== TEST COMPLETED ==========")
