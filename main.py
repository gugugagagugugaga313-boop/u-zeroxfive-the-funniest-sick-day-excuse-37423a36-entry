# One fixed line, written deterministically: no randomness, no network,
# no clock. Two runs must produce byte-identical output.
LINE = "I can't come in today — I got my head stuck in the stair rail proving to my kid it was impossible, and now I'm waiting for the fire brigade."

def main():
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
