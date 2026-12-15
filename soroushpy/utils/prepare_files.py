from contextlib import asynccontextmanager





@asynccontextmanager
async def open_files(*files: str, mode: str = "rb"):
    opened = []
    try:
        for file in files:
            opened.append(open(file, mode))
        if len(opened) == 1:
            yield opened[0]
        else:
            yield opened
    finally:
        for f in opened:
            f.close()