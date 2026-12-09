def read_faq(path):
    with open(path, "r") as file:
        content = file.read()
    sections = []
    lines = content.split("\n")
    title = ""
    answer = []
    for line in lines:
        if line.startswith("##"):
            if title:
                sections.append({
                    "title": title,
                    "answer": "\n".join(answer).strip()
                })
            title = line.replace("##", "").strip()
            answer = []
        else:
            if line.strip():
                answer.append(line.strip())
    if title:
        sections.append({
            "title": title,
            "answer": "\n".join(answer).strip()
        })
    return sections
# Read FAQ file
sections = read_faq("data/faq.md")
# Print all headings
print("FAQ Headings:")
for section in sections:
    print(section["title"])
# Print only first answer
print("\nFirst Answer:")
if sections:
    print(sections[0]["answer"])