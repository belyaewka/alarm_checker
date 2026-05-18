import json
import logging

import uvicorn
from fastapi import FastAPI
import aiofiles
from config import ALARM_FILE, LOGFILE

app = FastAPI()

logger = logging.getLogger(__name__)

logging.basicConfig(filename=LOGFILE,
                    format='%(asctime)s '
                           'LOGGER=%(name)s '
                           'MODULE=%(module)s.py '
                           'FUNC=%(funcName)s'
                           ' %(levelname)s '
                           '%(message)s',
                    datefmt='%d-%m-%Y %H:%M:%S',
                    level='INFO',
                    encoding='utf8')


@app.get("/")
async def root() -> dict:
    response = {}
    try:
        async with aiofiles.open(file=ALARM_FILE, mode='r', encoding='utf-8') as f:
            json_string = await f.read()
            response = json.loads(json_string)

    except Exception as ex:
        logger.error(f'Cannot get data from file, error = {ex.__class__.__name__}')

    return response


if __name__ == '__main__':
    uvicorn.run("main:app",
                host='10.1.150.28',
                port=5000,
                timeout_keep_alive=60,
                reload=True,
                log_level="debug",
                workers=1
                )
