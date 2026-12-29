from pathlib import Path
LINE = "Three years of drizzles at half pay and not one thank-you, so when a proper headliner hit during your eleven o'clock pitch, I gave the storm the encore - even an umbrella won't die for a boss who never fixed my broken rib."
def main():
    out = Path('/output'); out.mkdir(parents=True, exist_ok=True)
    (out / 'entry.txt').write_text(LINE, encoding='utf-8')
if __name__ == '__main__':
    main()
