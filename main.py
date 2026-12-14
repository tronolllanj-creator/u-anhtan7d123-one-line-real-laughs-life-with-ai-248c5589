import os

LINE = "My AI assistant resurfaced a photo of me smiling at a conference I avoided."

def main():
    """Print a single life-with-AI joke line to the configured output directory."""
    output_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    content = LINE + chr(10)

    if not (1 <= len(content) <= 140 and content.strip() and content.count(chr(10)) == 1):
        raise ValueError("Invalid content")

    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(content)

    print("daily-life one-liner shipped:", len(LINE), "chars")
    print(len(content))

if __name__ == "__main__":
    main()