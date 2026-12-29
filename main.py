from pathlib import Path
LINE = "Two years of drizzle cover for free, and the storm I finally clock out on is your 8 a.m. presentation - I flipped inside out, bowed like a bartender last call, and left you the drips as a tip."
def main():
    out = Path('/output'); out.mkdir(parents=True, exist_ok=True)
    (out / 'entry.txt').write_text(LINE, encoding='utf-8')
if __name__ == '__main__':
    main()
