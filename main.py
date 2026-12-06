"""Entry for the make.fun bounty that reviews the Moon as a restaurant."""

ENTRY = "The Earth view was breathtaking and the silence was five-star, but my pasta kept drifting off the plate, the waiter was 384,000 kilometers away, and dessert was just dust with good lighting."

def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
