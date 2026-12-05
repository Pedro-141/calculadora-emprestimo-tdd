"""Componente CalculadoraEmprestimo para regras de biblioteca universitária."""


class EmprestimoNegadoError(Exception):
    """Exceção de regra de negócio lançada quando um empréstimo é recusado."""


class CalculadoraEmprestimo:
    """Gerencia elegibilidade de empréstimos e cálculo de multas na biblioteca."""

    _REGRAS_PERFIL = {
        "graduacao": {"limite_livros": 3, "prazo_dias": 15},
        "pos_graduacao": {"limite_livros": 5, "prazo_dias": 30},
        "professor": {"limite_livros": 10, "prazo_dias": 45},
    }
    _DIAS_ISENCAO = 3
    _DIAS_FAIXA_INTERMEDIARIA = 10
    _VALOR_DIA_INTERMEDIARIO = 2.50
    _VALOR_DIA_EXCEDENTE = 5.00
    _TETO_MULTA = 150.00

    def _obter_regra_perfil(self, perfil: str) -> dict[str, int]:
        """Valida o perfil informado e retorna suas regras de limite e prazo."""
        if perfil not in self._REGRAS_PERFIL:
            raise ValueError("Perfil de usuário nulo ou desconhecido.")
        return self._REGRAS_PERFIL[perfil]

    @staticmethod
    def _validar_quantidades_emprestimo(
        livros_atuais: int,
        livros_solicitados: int,
    ) -> None:
        """Valida se as quantidades de livros informadas para empréstimo são válidas."""
        if livros_atuais < 0:
            raise ValueError("A quantidade de livros atuais não pode ser negativa.")
        if livros_solicitados <= 0:
            raise ValueError("A quantidade de livros solicitados deve ser positiva.")

    def validar_emprestimo(
        self,
        perfil: str,
        livros_atuais: int,
        livros_solicitados: int,
        possui_pendencias: bool,
    ) -> int:
        """Valida um novo empréstimo e retorna o prazo de devolução em dias."""
        regra = self._obter_regra_perfil(perfil)
        self._validar_quantidades_emprestimo(livros_atuais, livros_solicitados)

        if possui_pendencias:
            raise EmprestimoNegadoError(
                "Empréstimo recusado: usuário possui pendências financeiras ou atrasos."
            )

        if livros_atuais + livros_solicitados > regra["limite_livros"]:
            raise EmprestimoNegadoError(
                "Empréstimo recusado: limite de livros simultâneos excedido."
            )

        return regra["prazo_dias"]

    def calcular_multa(self, dias_atraso: int, perfil: str) -> float:
        """Calcula o valor da multa por dias de atraso."""
        self._obter_regra_perfil(perfil)

        if dias_atraso < 0:
            raise ValueError("A quantidade de dias de atraso não pode ser negativa.")

        if dias_atraso <= self._DIAS_ISENCAO:
            return 0.0

        if dias_atraso <= self._DIAS_FAIXA_INTERMEDIARIA:
            return dias_atraso * self._VALOR_DIA_INTERMEDIARIO

        dias_excedentes = dias_atraso - self._DIAS_FAIXA_INTERMEDIARIA
        multa = (
            self._DIAS_FAIXA_INTERMEDIARIA * self._VALOR_DIA_INTERMEDIARIO
            + dias_excedentes * self._VALOR_DIA_EXCEDENTE
        )
        return min(multa, self._TETO_MULTA)
