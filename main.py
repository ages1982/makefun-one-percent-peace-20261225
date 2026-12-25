"""Write the last line of a dying phone."""
import os

LINE = "Don't mourn me, plug me in — and if I die, tell the group chat I read all 847 messages and chose peace."
assert 1 <= len(LINE) <= 159
assert "\n" not in LINE

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)

if __name__ == "__main__":
    main()
