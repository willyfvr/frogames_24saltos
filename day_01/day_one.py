
from pathlib import Path

# I get the file 
open_list = Path(__file__).parent / "resources" / "dia-01-input.txt"

# I store the file.txt in an array
def upload_list(list):
  registers = []

  with open(list, "r", encoding="utf-8") as file_list:
    for line in file_list:
      if line.strip():
        hour, name, status = line.strip().split()
        registers.append({
          "hour": hour,
          "name": name,
          "status": status
        })
  return registers

def filter_list(list, field, value):
  # I ignore upper and lower cases
  return [
    r for r in list
    if r.get(field, "").lower() == value.lower()
  ]

data = upload_list(open_list)
ordered_data = sorted(data, key=lambda r: r["hour"])

def count_frogs(list):
  qty_frogs = 0
  qty_max = 0

  for register in list:
    status = register["status"].lower()

    if status == "entra":
      qty_frogs += 1
    elif status == "sale":
      qty_frogs -= 1

    if qty_frogs > qty_max:
      qty_max = qty_frogs

  return qty_max

cantidad_ranas = count_frogs(ordered_data)

# TODO: Falta evaluar entrada y salida a la misma hora
# TODO: REFACTORIZAR CODIGO


# print("QUANTITY FROGS IN:", qty_frogs_in)
print("cantidad maxima en el estanque:", cantidad_ranas)
# print("QUANTITY FROGS OUT:", qty_frogs_out)


