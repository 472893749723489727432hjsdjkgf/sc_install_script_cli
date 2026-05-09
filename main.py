import argparse
from src.install import install_track

def get_args() -> dict:

    parser = argparse.ArgumentParser(description="install track from soundcloud with url")

    parser.add_argument("url",help="url track")

    args = parser.parse_args()
    return args

def main():
    args = get_args()
    install_track(args.url)

if __name__ == "__main__":
    main()
    

