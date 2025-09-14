#mostrando a data , formato e alterando a data

from datetime import datetime, timedelta

# Data e hora atual
agora = datetime.now()
print(agora)

# Formatação de data
print(agora.strftime("%d/%m/%Y %H:%M:%S"))

# Operações com datas
amanha = agora + timedelta(days=1)
print(amanha)