# Paso 1: Definir valor actual del euro y el dolar con respecto al peso 

tipo_cambio_eur_a_mex = 23.70 #seria mejor obtener info de base de datos o api
tipo_cambio_usd_a_mex = 20.75 #seria mejor obtener info de base de datos o api

# Paso 2: Solicitar al usuario el tipo de conversion

tipo_conversion = input("Ingrese la moneda origen para la conversion (EUR/USD): ")

# Paso 3: Solcitar al usuario el monto a convertir

monto_a_convertir = float(input("Ingrese el monto a convertir: "))

# Paso 4: Realizar la conversion utilizando el tipo de cambio correspondiente
# Paso 5: Mostrar el resultado de la conversion al usuario

if tipo_conversion.upper() == "EUR":
    resultado = monto_a_convertir * tipo_cambio_eur_a_mex
    print("El resultado de la conversion EUR a MEX es:", resultado)
elif tipo_conversion.upper() == "USD":
    resultado = monto_a_convertir * tipo_cambio_usd_a_mex
    print("El resultado de la conversion USD a MEX es:", resultado)
else:
    print("No esta disponible este tipo de conversion actualmente")