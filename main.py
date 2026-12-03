import os


text = (
    "★☆☆☆☆ The locals route dinner and oxygen through the same pipe, turning "
    "every meal into a plumbing emergency. Staff recommended chewing carefully; "
    "I recommend separate plumbing and will not be returning."
)

assert 1 <= len(text) <= 250
assert text.count(".") <= 2

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as entry:
    entry.write(text)
