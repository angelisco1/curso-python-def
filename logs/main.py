import logging

logging.basicConfig(
    level=logging.DEBUG,
    filename="datos.log"
)

logging.debug("Datos: ...")
logging.info("Ha ido bien")
logging.warning("Cuidado!!!")
logging.error("Ha ocurrido un error")
logging.critical("Ha explotado todo")

formato1 = logging.Formatter(
    fmt="%(asctime)s: %(message)s"
)
formato2 = logging.Formatter(
    fmt="%(asctime)s: %(message)s",
    datefmt="%Y/%m/%d %H:%M"
)

logger1 = logging.getLogger("logger1")

handler1 = logging.FileHandler(filename="datos2.log")
handler1.setLevel(logging.DEBUG)

handler2 = logging.StreamHandler()
handler2.setLevel(logging.INFO)

logger1.addHandler(handler1)
logger1.addHandler(handler2)

handler1.setFormatter(formato1)
handler2.setFormatter(formato2)

logger1.info("Bla bla bla...")
logger1.debug("Datos: ...")
logger1.error("Ha ocurrido un error")

