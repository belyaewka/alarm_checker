import asyncio
from asyncua import Client
from config import OPC_SERVER, ALARMS_LIST, COMMON_ALARM_ID, ALARM_FILE, ALARMS_LOG_FILE, ALARM_CHECKER_DELAY
import logging
import aiofiles
import json
from datetime import datetime

logging.basicConfig(filename=ALARMS_LOG_FILE,
                    format='%(asctime)s '
                           'LOGGER=%(name)s '
                           'MODULE=%(module)s.py '
                           'FUNC=%(funcName)s'
                           ' %(levelname)s '
                           '%(message)s',
                    datefmt='%d-%m-%Y %H:%M:%S',
                    level='INFO',
                    encoding='utf8')

logger = logging.getLogger(__name__)


async def alarm_processing() -> tuple:
    # initial values
    common_alarm = 404
    active_alarm_list = []

    try:
        async with Client(url=OPC_SERVER) as client:

            # getting common alarm state
            com_al_node = client.get_node(nodeid=COMMON_ALARM_ID)
            com_al_raw = await com_al_node.read_value()
            common_alarm = int(com_al_raw)

            # processing alarms according to ALARMS_LIST
            for item in ALARMS_LIST:
                node = client.get_node(nodeid=item['node_id'])
                node_value = await node.read_value()

                if node_value:
                    active_alarm_list.append(item["name"])

    except Exception as e:
        logger.error(f'Cannot get OPC data, error = {e.__class__.__name__}')

    print(common_alarm, active_alarm_list)
    return common_alarm, active_alarm_list


async def response_constructor() -> dict:
    # timestamp
    now = datetime.now()
    dt = now.strftime("%d-%m-%Y %H:%M:%S")

    # get actual values
    com_al, alarm_list = await alarm_processing()

    # make one string
    alarms_string: str = ", ".join(alarm_list)

    # construct API response
    result_dict = {'dt': dt, 'com_al': com_al, 'active_alarms': alarms_string}

    return result_dict


async def save_to_json(data, filename=ALARM_FILE):
    # serialize to JSON string
    json_string = json.dumps(data, ensure_ascii=False, indent=None)

    # write to file
    async with aiofiles.open(filename, mode='w', encoding='utf-8') as f:
        await f.write(json_string)


async def alarms_main():
    while True:
        try:
            alarm_data = await response_constructor()
            await save_to_json(alarm_data)
        except Exception as e:
            logger.error(f'An error occured while alam checker is running {e.__class__.__name__}')

        await asyncio.sleep(ALARM_CHECKER_DELAY)


if __name__ == "__main__":
    asyncio.run(alarms_main())
