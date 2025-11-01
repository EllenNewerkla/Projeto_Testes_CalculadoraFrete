from typing import Optional


class CalculadoraFrete:
    def calcular(self, peso_kg: float, regiao: Optional[str]) -> float:
        if peso_kg is None or peso_kg <= 0:
            raise ValueError("peso_kg deve ser > 0")
        if regiao is None or not regiao.strip():
            raise ValueError("regiao nao pode ser nula/vazia")

        r = regiao.strip()
        if r == "Sudeste":
            fixo = 10.0
            adicional = 2.0
        elif r == "Sul":
            fixo = 15.0
            adicional = 2.5
        elif r == "Centro-Oeste":
            fixo = 20.0
            adicional = 3.0
        else:
            fixo = 30.0
            adicional = 5.0

        if peso_kg <= 1.0:
            return fixo
        extra = (peso_kg - 1.0) * adicional
        return fixo + extra