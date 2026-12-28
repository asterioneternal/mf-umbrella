from pathlib import Path
LINE = "I gave you one hundred drizzles for free, so when the first real storm offered me a clean exit and a front-row seat to your 2 o'clock scramble, I simply took the severance."
def main():
    out = Path('/output'); out.mkdir(parents=True, exist_ok=True)
    (out / 'entry.txt').write_text(LINE, encoding='utf-8')
if __name__ == '__main__':
    main()
