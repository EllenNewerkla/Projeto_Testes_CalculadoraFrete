import pytest
from projeto.src.calculadora_frete import CalculadoraFrete


class TestCalculadoraFrete:
    # Sudeste
    def test_deve_calcular_sudeste_peso_igual_a_um(self):
        # Arrange
        calc = CalculadoraFrete()
        # Act
        valor = calc.calcular(1.0, "Sudeste")
        # Assert
        assert valor == pytest.approx(10.0, rel=1e-6)

    def test_deve_calcular_sudeste_peso_acima_de_um(self):
        calc = CalculadoraFrete()
        valor = calc.calcular(1.5, "Sudeste")  # 10 + (0.5*2) = 11
        assert valor == pytest.approx(11.0, rel=1e-6)

    # Sul
    def test_deve_calcular_sul_peso_igual_a_um(self):
        calc = CalculadoraFrete()
        valor = calc.calcular(1.0, "Sul")
        assert valor == pytest.approx(15.0, rel=1e-6)

    def test_deve_calcular_sul_peso_acima_de_um(self):
        calc = CalculadoraFrete()
        valor = calc.calcular(2.0, "Sul")  # 15 + (1*2.5)=17.5
        assert valor == pytest.approx(17.5, rel=1e-6)

    # Centro-Oeste
    def test_deve_calcular_centro_oeste_peso_igual_a_um(self):
        calc = CalculadoraFrete()
        valor = calc.calcular(1.0, "Centro-Oeste")
        assert valor == pytest.approx(20.0, rel=1e-6)

    def test_deve_calcular_centro_oeste_peso_acima_de_um(self):
        calc = CalculadoraFrete()
        valor = calc.calcular(3.0, "Centro-Oeste")  # 20 + (2*3)=26
        assert valor == pytest.approx(26.0, rel=1e-6)

    # Outras regiões
    def test_deve_calcular_outras_regioes_peso_igual_a_um(self):
        calc = CalculadoraFrete()
        valor = calc.calcular(1.0, "Nordeste")
        assert valor == pytest.approx(30.0, rel=1e-6)

    def test_deve_calcular_outras_regioes_peso_acima_de_um(self):
        calc = CalculadoraFrete()
        valor = calc.calcular(2.2, "Norte")  # 30 + (1.2*5)=36
        assert valor == pytest.approx(36.0, rel=1e-6)

    # Exceções
    def test_deve_lancar_excecao_para_peso_zero_ou_negativo(self):
        calc = CalculadoraFrete()
        with pytest.raises(ValueError):
            calc.calcular(0.0, "Sudeste")
        with pytest.raises(ValueError):
            calc.calcular(-1.0, "Sul")

    def test_deve_lancar_excecao_para_regiao_nula_ou_vazia(self):
        calc = CalculadoraFrete()
        with pytest.raises(ValueError):
            calc.calcular(1.0, None)
        with pytest.raises(ValueError):
            calc.calcular(1.0, "   ")