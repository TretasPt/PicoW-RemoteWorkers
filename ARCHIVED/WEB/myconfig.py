from IOInterface import IOInterfaceIN, IOInterfaceOUT,IOInterface
from wifiInterface import wifiInterface

wifi = wifiInterface('','')


out = IOInterfaceOUT(15,"Light")
capIN = IOInterfaceIN(16,"External Capacitive Touch Sensor")
interfaces: list [IOInterface]= [
    out, capIN
    # IOInterfaceOUT(15,"Green LED"),
    # IOInterfaceOUT(14,"Yellow LED 1"),
    # IOInterfaceOUT(13,"Yellow LED 2"),
    # IOInterfaceOUT(12,"Red LED"),
    # # IOInterfaceOUT(10,"External Light"),
    # IOInterfaceIN(11,"External Capacitive Touch Sensor"),
]

def getWifi() -> tuple [str,str]:
    return wifi.getWifi()

def getInterfacesJSON() -> str:
    return "[\n"  + ",\n".join([interface.json() for interface in interfaces]) + "]";

def runAction(id:str,action:str) -> tuple[str,str]:
    for interface in interfaces:
        # print("debug",id,str(interface.getId()),str(interface.__pin) == id)
        if(str(interface.getId()) == id):
            return interface.runOperation(action)
    return "400 Bad arguments","Interface with id " + id + " not found."


def onCapacitivePress(unused):
    runAction("15","toggle")
capIN.updateIRQ(onCapacitivePress)