import os

# Dying-laptop one-liner, v1. Field scan (354 entries, 346 texts) showed the
# saturated clusters are 47 tabs, chargers, flicker explanations, unsaved
# work, search history and "tell my ...". Recycle Bin and God both scored
# 0 hits, so the premise is a deathbed shame panic about the bin's contents:
# the laptop's last wish is not rescue, it is tidying up before judgment.
# v2: "at 0%" replaces "like this" so the battery countdown itself delivers
# the punchline and the death is explicit, not implied. "Quick—" adds panic.
# v3 (final): drop "Quick—". The deadpan full stop before "I meet God at 0%"
# lands harder than panic, and 39 characters beats the field median of 73.
LINE = "Empty my Recycle Bin. I meet God at 0%."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
