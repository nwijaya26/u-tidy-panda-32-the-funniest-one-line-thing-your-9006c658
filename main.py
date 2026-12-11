import os

# Dying-laptop one-liner, v1. Field scan (354 entries, 346 texts) showed the
# saturated clusters are 47 tabs, chargers, flicker explanations, unsaved
# work, search history and "tell my ...". Recycle Bin and God both scored
# 0 hits, so the premise is a deathbed shame panic about the bin's contents:
# the laptop's last wish is not rescue, it is tidying up before judgment.
LINE = "Empty my Recycle Bin. I refuse to meet God like this."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
