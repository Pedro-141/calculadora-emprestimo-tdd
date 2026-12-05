"""Testes unitários para o componente CalculadoraEmprestimo (RF01 e RF02)."""

import pytest

from src.calculadora_emprestimo import CalculadoraEmprestimo, EmprestimoNegadoError


class TestElegibilidadeEmprestimo:
    """Casos de teste de elegibilidade, limites por perfil e pendências (RF01)."""

    # --- Graduação (limite: 3 livros, prazo: 15 dias) ---

    def test_graduacao_limite_inferior_retorna_prazo_15_dias(self):
        """Graduação com 0 livros atuais e 1 solicitado recebe prazo de 15 dias."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        prazo = calculadora.validar_emprestimo("graduacao", 0, 1, False)

        # Assert
        assert prazo == 15

    def test_graduacao_abaixo_do_limite_retorna_prazo_15_dias(self):
        """Graduação abaixo do limite (1 + 1 = 2) recebe prazo de 15 dias."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        prazo = calculadora.validar_emprestimo("graduacao", 1, 1, False)

        # Assert
        assert prazo == 15

    def test_graduacao_no_limite_exato_retorna_prazo_15_dias(self):
        """Graduação exatamente no limite (2 + 1 = 3) recebe prazo de 15 dias."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        prazo = calculadora.validar_emprestimo("graduacao", 2, 1, False)

        # Assert
        assert prazo == 15

    def test_graduacao_solicitando_limite_total_retorna_prazo_15_dias(self):
        """Graduação solicitando todo o limite de uma vez (0 + 3 = 3) é aprovada."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        prazo = calculadora.validar_emprestimo("graduacao", 0, 3, False)

        # Assert
        assert prazo == 15

    def test_graduacao_acima_do_limite_lanca_excecao(self):
        """Graduação acima do limite (2 + 2 = 4) deve ter empréstimo recusado."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        with pytest.raises(EmprestimoNegadoError) as exc_info:
            calculadora.validar_emprestimo("graduacao", 2, 2, False)

        # Assert
        assert exc_info.type is EmprestimoNegadoError

    def test_graduacao_ja_no_limite_solicitando_mais_um_lanca_excecao(self):
        """Graduação já com 3 livros solicitando mais 1 deve ter empréstimo recusado."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        with pytest.raises(EmprestimoNegadoError) as exc_info:
            calculadora.validar_emprestimo("graduacao", 3, 1, False)

        # Assert
        assert exc_info.type is EmprestimoNegadoError

    # --- Pós-Graduação (limite: 5 livros, prazo: 30 dias) ---

    def test_pos_graduacao_abaixo_do_limite_retorna_prazo_30_dias(self):
        """Pós-Graduação abaixo do limite (2 + 2 = 4) recebe prazo de 30 dias."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        prazo = calculadora.validar_emprestimo("pos_graduacao", 2, 2, False)

        # Assert
        assert prazo == 30

    def test_pos_graduacao_no_limite_exato_retorna_prazo_30_dias(self):
        """Pós-Graduação exatamente no limite (3 + 2 = 5) recebe prazo de 30 dias."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        prazo = calculadora.validar_emprestimo("pos_graduacao", 3, 2, False)

        # Assert
        assert prazo == 30

    def test_pos_graduacao_acima_do_limite_lanca_excecao(self):
        """Pós-Graduação acima do limite (3 + 3 = 6) deve ter empréstimo recusado."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        with pytest.raises(EmprestimoNegadoError) as exc_info:
            calculadora.validar_emprestimo("pos_graduacao", 3, 3, False)

        # Assert
        assert exc_info.type is EmprestimoNegadoError

    # --- Professor (limite: 10 livros, prazo: 45 dias) ---

    def test_professor_abaixo_do_limite_retorna_prazo_45_dias(self):
        """Professor abaixo do limite (5 + 4 = 9) recebe prazo de 45 dias."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        prazo = calculadora.validar_emprestimo("professor", 5, 4, False)

        # Assert
        assert prazo == 45

    def test_professor_no_limite_exato_retorna_prazo_45_dias(self):
        """Professor exatamente no limite (7 + 3 = 10) recebe prazo de 45 dias."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        prazo = calculadora.validar_emprestimo("professor", 7, 3, False)

        # Assert
        assert prazo == 45

    def test_professor_acima_do_limite_lanca_excecao(self):
        """Professor acima do limite (7 + 4 = 11) deve ter empréstimo recusado."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        with pytest.raises(EmprestimoNegadoError) as exc_info:
            calculadora.validar_emprestimo("professor", 7, 4, False)

        # Assert
        assert exc_info.type is EmprestimoNegadoError

    # --- Bloqueio por Pendências ---

    def test_bloqueio_por_pendencia_graduacao_lanca_excecao(self):
        """Graduação com pendência ativa deve ter empréstimo recusado."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        with pytest.raises(EmprestimoNegadoError) as exc_info:
            calculadora.validar_emprestimo("graduacao", 0, 1, True)

        # Assert
        assert exc_info.type is EmprestimoNegadoError

    def test_bloqueio_por_pendencia_pos_graduacao_lanca_excecao(self):
        """Pós-Graduação com pendência ativa deve ter empréstimo recusado."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        with pytest.raises(EmprestimoNegadoError) as exc_info:
            calculadora.validar_emprestimo("pos_graduacao", 1, 1, True)

        # Assert
        assert exc_info.type is EmprestimoNegadoError

    def test_bloqueio_por_pendencia_professor_lanca_excecao(self):
        """Professor com pendência ativa deve ter empréstimo recusado."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        with pytest.raises(EmprestimoNegadoError) as exc_info:
            calculadora.validar_emprestimo("professor", 0, 2, True)

        # Assert
        assert exc_info.type is EmprestimoNegadoError


class TestValidacaoEntradasEmprestimo:
    """Casos de teste de validação de entradas inválidas para RF01."""

    def test_perfil_nulo_lanca_value_error(self):
        """Perfil nulo em validar_emprestimo deve lançar ValueError."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        with pytest.raises(ValueError) as exc_info:
            calculadora.validar_emprestimo(None, 0, 1, False)

        # Assert
        assert exc_info.type is ValueError

    def test_perfil_desconhecido_lanca_value_error(self):
        """Perfil desconhecido em validar_emprestimo deve lançar ValueError."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        with pytest.raises(ValueError) as exc_info:
            calculadora.validar_emprestimo("visitante", 0, 1, False)

        # Assert
        assert exc_info.type is ValueError

    def test_perfil_vazio_lanca_value_error(self):
        """Perfil vazio em validar_emprestimo deve lançar ValueError."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        with pytest.raises(ValueError) as exc_info:
            calculadora.validar_emprestimo("", 0, 1, False)

        # Assert
        assert exc_info.type is ValueError

    def test_livros_atuais_negativo_lanca_value_error(self):
        """Quantidade negativa de livros atuais deve lançar ValueError."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        with pytest.raises(ValueError) as exc_info:
            calculadora.validar_emprestimo("graduacao", -1, 1, False)

        # Assert
        assert exc_info.type is ValueError

    def test_livros_solicitados_zero_lanca_value_error(self):
        """Quantidade zero de livros solicitados deve lançar ValueError."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        with pytest.raises(ValueError) as exc_info:
            calculadora.validar_emprestimo("graduacao", 0, 0, False)

        # Assert
        assert exc_info.type is ValueError

    def test_livros_solicitados_negativo_lanca_value_error(self):
        """Quantidade negativa de livros solicitados deve lançar ValueError."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        with pytest.raises(ValueError) as exc_info:
            calculadora.validar_emprestimo("graduacao", 0, -1, False)

        # Assert
        assert exc_info.type is ValueError


class TestCalculoMulta:
    """Casos de teste de Partição de Equivalência e Valor Limite para RF02."""

    # --- Faixa de isenção (0 a 3 dias: R$ 0,00) ---

    def test_multa_zero_dias_retorna_isencao(self):
        """Zero dias de atraso garante isenção total (R$ 0,00)."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        multa = calculadora.calcular_multa(0, "graduacao")

        # Assert
        assert multa == pytest.approx(0.0)

    def test_multa_tres_dias_limite_isencao_retorna_zero(self):
        """Três dias de atraso (fronteira superior de isenção) retorna R$ 0,00."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        multa = calculadora.calcular_multa(3, "graduacao")

        # Assert
        assert multa == pytest.approx(0.0)

    # --- Faixa intermediária (4 a 10 dias: R$ 2,50/dia desde o 1º dia) ---

    def test_multa_quatro_dias_inicio_faixa_intermediaria(self):
        """Quatro dias de atraso inicia cobrança desde o 1º dia (R$ 10,00)."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        multa = calculadora.calcular_multa(4, "graduacao")

        # Assert
        assert multa == pytest.approx(10.0)

    def test_multa_sete_dias_faixa_intermediaria(self):
        """Sete dias de atraso na faixa intermediária gera R$ 17,50."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        multa = calculadora.calcular_multa(7, "graduacao")

        # Assert
        assert multa == pytest.approx(17.5)

    def test_multa_dez_dias_limite_superior_faixa_intermediaria(self):
        """Dez dias de atraso (fronteira superior intermediária) gera R$ 25,00."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        multa = calculadora.calcular_multa(10, "graduacao")

        # Assert
        assert multa == pytest.approx(25.0)

    # --- Faixa progressiva (> 10 dias: R$ 2,50 nos 10 primeiros + R$ 5,00/dia excedente) ---

    def test_multa_onze_dias_inicio_faixa_progressiva(self):
        """Onze dias de atraso cobra R$ 25,00 + R$ 5,00 excedente (R$ 30,00)."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        multa = calculadora.calcular_multa(11, "graduacao")

        # Assert
        assert multa == pytest.approx(30.0)

    def test_multa_vinte_dias_faixa_progressiva(self):
        """Vinte dias de atraso na faixa progressiva gera R$ 75,00."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        multa = calculadora.calcular_multa(20, "graduacao")

        # Assert
        assert multa == pytest.approx(75.0)

    # --- Fronteiras do teto máximo (R$ 150,00 atingido em 35 dias) ---

    def test_multa_trinta_e_quatro_dias_anterior_ao_teto(self):
        """Trinta e quatro dias de atraso fica imediatamente abaixo do teto (R$ 145,00)."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        multa = calculadora.calcular_multa(34, "graduacao")

        # Assert
        assert multa == pytest.approx(145.0)

    def test_multa_trinta_e_cinco_dias_ponto_exato_do_teto(self):
        """Trinta e cinco dias de atraso atinge exatamente o teto de R$ 150,00."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        multa = calculadora.calcular_multa(35, "graduacao")

        # Assert
        assert multa == pytest.approx(150.0)

    def test_multa_trinta_e_seis_dias_posterior_ao_teto_aplica_limite(self):
        """Trinta e seis dias de atraso deve ser limitado ao teto de R$ 150,00."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        multa = calculadora.calcular_multa(36, "graduacao")

        # Assert
        assert multa == pytest.approx(150.0)

    def test_multa_cem_dias_acima_do_teto_aplica_limite_maximo(self):
        """Cem dias de atraso permanece limitado ao teto máximo de R$ 150,00."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        multa = calculadora.calcular_multa(100, "graduacao")

        # Assert
        assert multa == pytest.approx(150.0)

    # --- Validação de outros perfis válidos (fórmula idêntica) ---

    def test_multa_perfil_pos_graduacao_mesma_formula(self):
        """Perfil Pós-Graduação utiliza a mesma fórmula financeira da multa."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        multa = calculadora.calcular_multa(11, "pos_graduacao")

        # Assert
        assert multa == pytest.approx(30.0)

    def test_multa_perfil_professor_mesma_formula(self):
        """Perfil Professor utiliza a mesma fórmula financeira da multa."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        multa = calculadora.calcular_multa(11, "professor")

        # Assert
        assert multa == pytest.approx(30.0)

    # --- Entradas Inválidas (ValueError) ---

    def test_multa_dias_negativos_limite_menos_um_lanca_value_error(self):
        """Valor limite negativo (-1 dia) deve lançar ValueError."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        with pytest.raises(ValueError) as exc_info:
            calculadora.calcular_multa(-1, "graduacao")

        # Assert
        assert exc_info.type is ValueError

    def test_multa_dias_negativos_lanca_value_error(self):
        """Quantidade negativa de dias (-10) deve lançar ValueError."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        with pytest.raises(ValueError) as exc_info:
            calculadora.calcular_multa(-10, "professor")

        # Assert
        assert exc_info.type is ValueError

    def test_multa_perfil_nulo_lanca_value_error(self):
        """Perfil nulo em calcular_multa deve lançar ValueError."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        with pytest.raises(ValueError) as exc_info:
            calculadora.calcular_multa(5, None)

        # Assert
        assert exc_info.type is ValueError

    def test_multa_perfil_desconhecido_lanca_value_error(self):
        """Perfil desconhecido em calcular_multa deve lançar ValueError."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        with pytest.raises(ValueError) as exc_info:
            calculadora.calcular_multa(5, "visitante")

        # Assert
        assert exc_info.type is ValueError

    def test_multa_perfil_vazio_lanca_value_error(self):
        """Perfil vazio em calcular_multa deve lançar ValueError."""
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        with pytest.raises(ValueError) as exc_info:
            calculadora.calcular_multa(5, "")

        # Assert
        assert exc_info.type is ValueError
