import logging

import uvicorn


def main():
    logging.basicConfig(
        level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s"
    )
    return uvicorn.run(
        app="pybot.api.routes:app", host="0.0.0.0", port=8000, reload=True
    )


if __name__ == "__main__":
    main()
