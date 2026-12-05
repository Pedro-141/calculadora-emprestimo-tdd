"""Testes unitários para o componente CalculadoraEmprestimo (RF01)."""

import pytest

from src.calculadora_emprestimo import CalculadoraEmprestimo, EmprestimoNegadoError


class TestElegibilidadeEmprestimo:
    """Casos de teste de Partição de Equivalência e Valor Limite para RF01."""

    # --- Graduação (limite: 3 livros, prazo: 15 dias) ---

    def test_graduacao_limite_inferior_retorna_prazo_15_dias(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        prazo = calculadora.validar_emprestimo("graduacao", 0, 1, False)

        # Assert
        assert prazo == 15

    def test_graduacao_abaixo_do_limite_retorna_prazo_15_dias(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        prazo = calculadora.validar_emprestimo("graduacao", 1, 1, False)

        # Assert
        assert prazo == 15

    def test_graduacao_no_limite_exato_retorna_prazo_15_dias(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        prazo = calculadora.validar_emprestimo("graduacao", 2, 1, False)

        # Assert
        assert prazo == 15

    def test_graduacao_solicitando_limite_total_retorna_prazo_15_dias(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        prazo = calculadora.validar_emprestimo("graduacao", 0, 3, False)

        # Assert
        assert prazo == 15

    def test_graduacao_acima_do_limite_lanca_excecao(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        with pytest.raises(EmprestimoNegadoError) as exc_info:
            calculadora.validar_emprestimo("graduacao", 2, 2, False)

        # Assert
        assert exc_info.type is EmprestimoNegadoError

    def test_graduacao_ja_no_limite_solicitando_mais_um_lanca_excecao(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        with pytest.raises(EmprestimoNegadoError) as exc_info:
            calculadora.validar_emprestimo("graduacao", 3, 1, False)

        # Assert
        assert exc_info.type is EmprestimoNegadoError

    # --- Pós-Graduação (limite: 5 livros, prazo: 30 dias) ---

    def test_pos_graduacao_abaixo_do_limite_retorna_prazo_30_dias(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        prazo = calculadora.validar_emprestimo("pos_graduacao", 2, 2, False)

        # Assert
        assert prazo == 30

    def test_pos_graduacao_no_limite_exato_retorna_prazo_30_dias(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        prazo = calculadora.validar_emprestimo("pos_graduacao", 3, 2, False)

        # Assert
        assert prazo == 30

    def test_pos_graduacao_acima_do_limite_lanca_excecao(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        with pytest.raises(EmprestimoNegadoError) as exc_info:
            calculadora.validar_emprestimo("pos_graduacao", 3, 3, False)

        # Assert
        assert exc_info.type is EmprestimoNegadoError

    # --- Professor (limite: 10 livros, prazo: 45 dias) ---

    def test_professor_abaixo_do_limite_retorna_prazo_45_dias(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        prazo = calculadora.validar_emprestimo("professor", 5, 4, False)

        # Assert
        assert prazo == 45

    def test_professor_no_limite_exato_retorna_prazo_45_dias(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        prazo = calculadora.validar_emprestimo("professor", 7, 3, False)

        # Assert
        assert prazo == 45

    def test_professor_acima_do_limite_lanca_excecao(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        with pytest.raises(EmprestimoNegadoError) as exc_info:
            calculadora.validar_emprestimo("professor", 7, 4, False)

        # Assert
        assert exc_info.type is EmprestimoNegadoError

    # --- Bloqueio por Pendências ---

    def test_bloqueio_por_pendencia_graduacao_lanca_excecao(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        with pytest.raises(EmprestimoNegadoError) as exc_info:
            calculadora.validar_emprestimo("graduacao", 0, 1, True)

        # Assert
        assert exc_info.type is EmprestimoNegadoError

    def test_bloqueio_por_pendencia_pos_graduacao_lanca_excecao(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        with pytest.raises(EmprestimoNegadoError) as exc_info:
            calculadora.validar_emprestimo("pos_graduacao", 1, 1, True)

        # Assert
        assert exc_info.type is EmprestimoNegadoError

    def test_bloqueio_por_pendencia_professor_lanca_excecao(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        with pytest.raises(EmprestimoNegadoError) as exc_info:
            calculadora.validar_emprestimo("professor", 0, 2, True)

        # Assert
        assert exc_info.type is EmprestimoNegadoError

    # --- Entradas Inválidas (ValueError) ---

    def test_perfil_nulo_lanca_value_error(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        with pytest.raises(ValueError) as exc_info:
            calculadora.validar_emprestimo(None, 0, 1, False)

        # Assert
        assert exc_info.type is ValueError

    def test_perfil_desconhecido_lanca_value_error(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        with pytest.raises(ValueError) as exc_info:
            calculadora.validar_emprestimo("visitante", 0, 1, False)

        # Assert
        assert exc_info.type is ValueError

    def test_perfil_vazio_lanca_value_error(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        with pytest.raises(ValueError) as exc_info:
            calculadora.validar_emprestimo("", 0, 1, False)

        # Assert
        assert exc_info.type is ValueError

    def test_livros_atuais_negativo_lanca_value_error(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        with pytest.raises(ValueError) as exc_info:
            calculadora.validar_emprestimo("graduacao", -1, 1, False)

        # Assert
        assert exc_info.type is ValueError

    def test_livros_solicitados_zero_lanca_value_error(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        with pytest.raises(ValueError) as exc_info:
            calculadora.validar_emprestimo("graduacao", 0, 0, False)

        # Assert
        assert exc_info.type is ValueError

    def test_livros_solicitados_negativo_lanca_value_error(self):
        # Arrange
        calculadora = CalculadoraEmprestimo()

        # Act
        with pytest.raises(ValueError) as exc_info:
            calculadora.validar_emprestimo("graduacao", 0, -1, False)

        # Assert
        assert exc_info.type is ValueError
