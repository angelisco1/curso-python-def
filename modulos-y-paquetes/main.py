# - test_validar_password.py
# - constantes.py
# - mis_utils
#     -- traductor.py
#     -- validador.py
#     -- __init__.py

# import constantes
#
# print(constantes.PI)
# print(constantes.TOKEN)

# from constantes import PI as MIPI
# from math import pi
#
# print(MIPI)
# print(pi)

import constantes as csts
print(csts.PI)

# import mis_utils.traductor as tr
#
# print(tr.traducir("hola", "it"))
# print(tr.traducir("adios", "en"))
# print(tr.traducir("hola", "fr"))
# print(tr.traducir("no-existe", "en"))

# from mis_utils.traductor import traducir

from mis_utils import traducir, validar_password
# from mis_utils.traductor import TRADUCCIONES

print(traducir("hola", "it"))
print(traducir("adios", "en"))
print(traducir("hola", "fr"))
print(traducir("no-existe", "en"))

# import mis_utils
# mis_utils.traducir()

print(validar_password("abc1234-"))
print(validar_password("abCU"))