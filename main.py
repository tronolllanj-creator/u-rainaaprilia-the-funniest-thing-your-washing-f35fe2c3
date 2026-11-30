"""3pm lint cycle sentiment entry."""
# Pinned line: the judge scores this exact line; write it verbatim.
import os

LINE = "I don't care about the heat death of the universe, I care about the 3pm lint cycle."

def main():
    content = LINE + "\n"
    assert 1 <= len(content) <= 280, "Content length out of bounds"
    assert content.strip() != "", "Content is only whitespace"
    assert content.count("\n") == 1 and content.endswith("\n"), "Content is not a single line"
    
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    
    with open(out_path, "w") as f:
        f.write(content)
        
    print(f"{out_path} {len(content)}")

if __name__ == "__main__":
    main()
