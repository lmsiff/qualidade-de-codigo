"""
Módulo de conversão de temperaturas entre Celsius, Fahrenheit e Kelvin.

Escalas suportadas:
    - Celsius (C)
    - Fahrenheit (F)
    - Kelvin (K)
"""

# Constante física usada na conversão para/de Kelvin (zero absoluto = -273.15°C)
KELVIN_OFFSET = 273.15


def celsius_to_fahrenheit(celsius: float) -> float:
    """
    Converte temperatura de Celsius para Fahrenheit.

    Fórmula: F = C × 9/5 + 32

    Args:
        celsius: Temperatura em graus Celsius.

    Returns:
        Temperatura equivalente em graus Fahrenheit.

    Example:
        >>> celsius_to_fahrenheit(0)
        32.0
        >>> celsius_to_fahrenheit(100)
        212.0
    """
    return celsius * 9 / 5 + 32


def fahrenheit_to_celsius(fahrenheit: float) -> float:
    """
    Converte temperatura de Fahrenheit para Celsius.

    Fórmula: C = (F - 32) × 5/9

    Args:
        fahrenheit: Temperatura em graus Fahrenheit.

    Returns:
        Temperatura equivalente em graus Celsius.

    Example:
        >>> fahrenheit_to_celsius(32)
        0.0
        >>> fahrenheit_to_celsius(212)
        100.0
    """
    return (fahrenheit - 32) * 5 / 9


def celsius_to_kelvin(celsius: float) -> float:
    """
    Converte temperatura de Celsius para Kelvin.

    Fórmula: K = C + 273.15

    Args:
        celsius: Temperatura em graus Celsius.

    Returns:
        Temperatura equivalente em Kelvin.

    Example:
        >>> celsius_to_kelvin(0)
        273.15
        >>> celsius_to_kelvin(-273.15)
        0.0
    """
    return celsius + KELVIN_OFFSET


def kelvin_to_celsius(kelvin: float) -> float:
    """
    Converte temperatura de Kelvin para Celsius.

    Fórmula: C = K - 273.15

    Args:
        kelvin: Temperatura em Kelvin. Deve ser >= 0.

    Returns:
        Temperatura equivalente em graus Celsius.

    Example:
        >>> kelvin_to_celsius(273.15)
        0.0
    """
    return kelvin - KELVIN_OFFSET


def fahrenheit_to_kelvin(fahrenheit: float) -> float:
    """
    Converte temperatura de Fahrenheit para Kelvin.

    Fórmula: K = (F - 32) × 5/9 + 273.15

    Args:
        fahrenheit: Temperatura em graus Fahrenheit.

    Returns:
        Temperatura equivalente em Kelvin.

    Example:
        >>> fahrenheit_to_kelvin(32)
        273.15
    """
    return celsius_to_kelvin(fahrenheit_to_celsius(fahrenheit))


def kelvin_to_fahrenheit(kelvin: float) -> float:
    """
    Converte temperatura de Kelvin para Fahrenheit.

    Fórmula: F = (K - 273.15) × 9/5 + 32

    Args:
        kelvin: Temperatura em Kelvin. Deve ser >= 0.

    Returns:
        Temperatura equivalente em graus Fahrenheit.

    Example:
        >>> kelvin_to_fahrenheit(273.15)
        32.0
    """
    return celsius_to_fahrenheit(kelvin_to_celsius(kelvin))


if __name__ == "__main__":
    print(f"100°C em Fahrenheit: {celsius_to_fahrenheit(100):.2f}°F")
    print(f"0°C em Kelvin:       {celsius_to_kelvin(0):.2f} K")
    print(f"212°F em Celsius:    {fahrenheit_to_celsius(212):.2f}°C")
