def analizar_numeros(*args, **kwargs):
    """Analiza números y muestra pares o impares según parámetros opcionales."""
    pares = [n for n in args if n % 2 == 0]
    impares = [n for n in args if n % 2 != 0]

    if kwargs.get("mostrar_pares", False):
        print(f"Números pares: {pares} (Total: {len(pares)})")
    if kwargs.get("mostrar_impares", False):
        print(f"Números impares: {impares} (Total: {len(impares)})")
        