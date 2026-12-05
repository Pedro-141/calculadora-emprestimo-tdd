"""Componente CalculadoraEmprestimo para regras de biblioteca universitária."""


class EmprestimoNegadoError(Exception):
    """Exceção de regra de negócio lançada quando um empréstimo é recusado."""


class CalculadoraEmprestimo:
    """Gerencia elegibilidade de empréstimos em uma biblioteca universitária."""

    def validar_emprestimo(
        self,
        perfil: str,
        livros_atuais: int,
        livros_solicitados: int,
        possui_pendencias: bool,
    ) -> int:
        """Valida um novo empréstimo e retorna o prazo de devolução em dias."""
        raise NotImplementedError("RF01 ainda não implementado.")
