# OPC UA server
OPC_SERVER = "opc.tcp://10.168.1.5:4840"

# files
ALARM_FILE = r"C:\Users\Administrator\PycharmProjects\duoning_opc\alarms.json"
LOGFILE = r"C:\Users\Administrator\PycharmProjects\duoning_opc\alarms.log"
ALARMS_LOG_FILE = r"C:\Users\Administrator\PycharmProjects\duoning_opc\checker.log"

ALARM_CHECKER_DELAY = 15

# Sound and Alarm Light Active
COMMON_ALARM_ID = 'ns=4;i=1626'


ALARMS_LIST = (
    {'number': 0, 'name': 'GENERAL ALARM', 'node_id': 'ns=4;i=1626'},
    {'number': 1, 'name': 'DO_Hi_Alarm', 'node_id': 'ns=4;i=1670'},
    {'number': 2, 'name': 'DO_Hi_Hi_Alarm', 'node_id': 'ns=4;i=1674'},
    {'number': 3, 'name': 'DO_HardwareAlarm', 'node_id': 'ns=4;i=1662'},
    {'number': 4, 'name': 'DO_Low_Alarm', 'node_id': 'ns=4;i=1671'},
    {'number': 5, 'name': 'DO_Low_Low_Alarm', 'node_id': 'ns=4;i=1675'},
    {'number': 6, 'name': 'EmergencyButton_Alarm', 'node_id': 'ns=4;i=1629'},
    {'number': 7, 'name': 'MFC1_Alarm', 'node_id': 'ns=4;i=1640'},
    {'number': 8, 'name': 'MFC2_Alarm', 'node_id': 'ns=4;i=1641'},
    {'number': 9, 'name': 'MFC3_Alarm', 'node_id': 'ns=4;i=1639'},
    {'number': 10, 'name': 'MFC4_Alarm', 'node_id': 'ns=4;i=1643'},
    {'number': 11, 'name': 'MFC5_Alarm', 'node_id': 'ns=4;i=1642'},
    {'number': 12, 'name': 'MFC6_Alarm', 'node_id': 'ns=4;i=1644'},
    {'number': 13, 'name': 'MFC7_Alarm', 'node_id': 'ns=4;i=1645'},
    {'number': 14, 'name': 'Power_Lost_Alarm', 'node_id': 'ns=4;i=1630'},
    {'number': 15, 'name': 'Pressure_Hi_Alarm', 'node_id': 'ns=4;i=1706'},
    {'number': 16, 'name': 'Pressure_Hi_Hi_Alarm', 'node_id': 'ns=4;i=1712'},
    {'number': 17, 'name': 'Pressure_Low_Alarm', 'node_id': 'ns=4;i=1707'},
    {'number': 18, 'name': 'Pressure_Low_Low_Alarm', 'node_id': 'ns=4;i=1713'},
    {'number': 19, 'name': 'Stirrer_Hi_Alarm', 'node_id': 'ns=4;i=1730'},
    {'number': 20, 'name': 'Stirrer_Hi_Hi_Alarm', 'node_id': 'ns=4;i=1736'},
    {'number': 21, 'name': 'Stirrer_Low_Alarm', 'node_id': 'ns=4;i=1731'},
    {'number': 22, 'name': 'Stir_Low_Low_Alarm', 'node_id': 'ns=4;i=1737'},
    {'number': 23, 'name': 'TCU_Alarm', 'node_id': 'ns=4;i=1628'},
    {'number': 24, 'name': 'TCU_Disconnected_Alarm', 'node_id': 'ns=4;i=1627'},
    {'number': 25, 'name': 'TCU_Error', 'node_id': 'ns=4;i=1660'},
    {'number': 26, 'name': 'TCU_Disconnect', 'node_id': 'ns=4;i=1661'},
    {'number': 27, 'name': 'Temperature_Hi_Alarm', 'node_id': 'ns=4;i=1694'},
    {'number': 28, 'name': 'Temperature_Hi_Hi_Alarm', 'node_id': 'ns=4;i=1700'},
    {'number': 29, 'name': 'Temperature_Low_Alarm', 'node_id': 'ns=4;i=1695'},
    {'number': 30, 'name': 'Temperature_Low_Low_Alarm', 'node_id': 'ns=4;i=1701'},
    {'number': 31, 'name': 'Weight_Hi_Alarm', 'node_id': 'ns=4;i=1718'},
    {'number': 32, 'name': 'Weight_Hi_Hi_Alarm', 'node_id': 'ns=4;i=1724'},
    {'number': 33, 'name': 'Weight_Low_Alarm', 'node_id': 'ns=4;i=1719'},
    {'number': 34, 'name': 'Weight_Low_Low_Alarm', 'node_id': 'ns=4;i=1725'},
    {'number': 35, 'name': 'pH_Hi_Alarm', 'node_id': 'ns=4;i=1682'},
    {'number': 36, 'name': 'pH_Hi_Hi_Alarm', 'node_id': 'ns=4;i=1688'},
    {'number': 37, 'name': 'pH_Hardware_Alarm', 'node_id': 'ns=4;i=1663'},
    {'number': 38, 'name': 'pH_Low_Alarm', 'node_id': 'ns=4;i=1683'},
    {'number': 39, 'name': 'pH_Low_Low_Alarm', 'node_id': 'ns=4;i=1689'},
    )
