TEXT = "Human: 2.5 million sweat glands but I still melt mid-handshake, and my brain re-airs my wave at the neighbor waving behind me — 3 stars."

def emit():
    print(TEXT)


def save():
    try:
        import os
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")
    except Exception:
        pass


if __name__ == "__main__":
    emit()
    save()
