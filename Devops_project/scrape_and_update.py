import requests
from bs4 import BeautifulSoup

# All NVIDIA pages you want to scrape
pages = [
    "https://www.nvidia.com/en-us/data-center/tesla-v100/",
    "https://www.nvidia.com/en-us/data-center/a100/",
    "https://www.nvidia.com/en-us/data-center/h100/",
    "https://www.nvidia.com/en-us/data-center/tensor-core/",
    "https://developer.nvidia.com/cuda-zone",
    "https://www.nvidia.com/en-us/data-center/nvlink/",
]

def scrape_page(url):
    print(f"Scraping: {url}")
    html = requests.get(url).text
    soup = BeautifulSoup(html, "html.parser")
    return soup.get_text(separator="\n")

all_text = ""

for url in pages:
    try:
        all_text += scrape_page(url)
        all_text += "\n\n"
    except:
        print("Cannot scrape:", url)

# CLEAN TEXT (simple)
cleaned = []
for line in all_text.split("\n"):
    line = line.strip()
    if len(line) < 5: 
        continue
    if "javascript" in line.lower():
        continue
    cleaned.append(line)

# SAVE TO knowledge.txt
with open("knowledge.txt", "w", encoding="utf-8") as f:
    for line in cleaned:
        f.write(line + "\n")

print("\n✔ DONE! knowledge.txt updated with NVIDIA information.\n")
