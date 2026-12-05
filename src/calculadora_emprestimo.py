"""Componente CalculadoraEmprestimo para regras de biblioteca universitária."""


class EmprestimoNegadoError(Exception):
    """Exceção de regra de negócio lançada quando um empréstimo é recusado."""


class CalculadoraEmprestimo:
    """Gerencia elegibilidade de empréstimos em uma biblioteca universitária."""

    _REGRAS_PERFIL = {
        "graduacao": {"limite_livros": 3, "prazo_dias": 15},
        "pos_graduacao": {"limite_livros": 5, "prazo_dias": 30},
        "professor": {"limite_livros": 10, "prazo_dias": 45},
    }

    def validar_emprestimo(
        self,
        perfil: str,
        livros_atuais: int,
        livros_solicitados: int,
        possui_pendencias: bool,
    ) -> int:
        """Valida um novo empréstimo e retorna o prazo de devolução em dias."""
        if perfil not in self._REGRAS_PERFIL:
            raise ValueError("Perfil de usuário nulo ou desconhecido.")

        if livros_atuais < 0:
            raise ValueError("A quantidade de livros atuais não pode ser negativa.")

        if livros_solicitados <= 0:
            raise ValueError("A quantidade de livros solicitados deve ser positiva.")

        if possui_pendencias:
            raise EmprestimoNegadoError(
                "Empréstimo recusado: usuário possui pendências financeiras ou atrasos."
            )

        regra = self._REGRAS_PERFIL[perfil]
        if livros_atuais + livros_solicitados > regra["limite_livros"]:
            raise EmprestimoNegadoError(
                "Empréstimo recusado: limite de livros simultâneos excedido."
            )

        return regra["prazo_dias"]

    def calcular_multa(self, dias_atraso: int, perfil: str) -> float:
        """Calcula o valor da multa por dias de atraso."""
        raise NotImplementedError("RF02 ainda não implementado.")
