"""
Projeto 07: Planejador de Clima para Viagens
Descrição: Neste laboratório, utilizo instruções condicionais para determinar se o
deslocamento diário é possível com base nas condições climáticas, na distância a
percorrer e na disponibilidade de um veículo.
"""

distance_mi = 5
is_raining = False
has_bike = True
has_car = False
has_ride_share_app = False

if not distance_mi:
    print(False)
elif distance_mi <= 1:
    if not is_raining:
        print(True)
    else:
        print(False)
elif distance_mi <= 6:
    if has_bike and not is_raining:
        print(True)
    else:
        print(False)
else:
    if has_car or has_ride_share_app:
        print(True)
    else:
        print(False)
