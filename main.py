from pathlib import Path
LINE = "A hundred drizzles I covered unpaid, but that gust on Fifth Avenue during your nine o'clock interview was a headliner storm, and I don't open for anyone - my flip inside out was my two weeks' notice."
def main():
    out = Path('/output'); out.mkdir(parents=True, exist_ok=True)
    (out / 'entry.txt').write_text(LINE, encoding='utf-8')
if __name__ == '__main__':
    main()
