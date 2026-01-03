from datetime import datetime
from abc import ABC, abstractmethod
from typing import List


class Cliente:
    def __init__(self, endereco: str):
        self.endereco = endereco
        self.contas: List["Conta"] = []

    def adicionar_conta(self, conta: "Conta"):
        if conta not in self.contas:
            self.contas.append(conta)
        else:
            raise ValueError("Conta já associada ao cliente.")

class Conta:
    def __init__(self, numero: int, agencia: str, cliente: Cliente, saldo_inicial: float = 0.0):
        self.numero = numero
        self.agencia = agencia
        self.cliente = cliente
        self._saldo = saldo_inicial
        self.historico = Historico()

        cliente.adicionar_conta(self)

    @property
    def saldo(self) -> float:
        return self._saldo

    def depositar(self, valor: float):
        if valor <= 0:
            raise ValueError("Valor de depósito inválido.")

        self._saldo += valor
        self.historico.adicionar(f"Depósito de R${valor:.2f}")

    def sacar(self, valor: float):
        if valor <= 0:
            raise ValueError("Valor de saque inválido.")

        if valor > self._saldo:
            raise ValueError("Saldo insuficiente.")

        self._saldo -= valor
        self.historico.adicionar(f"Saque de R${valor:.2f}")


class ContaCorrente(Conta):
    def __init__(
        self,
        numero: int,
        agencia: str,
        cliente: Cliente,
        saldo_inicial: float = 0.0,
        limite: float = 500.0,
        limite_saques: int = 3
    ):
        super().__init__(numero, agencia, cliente, saldo_inicial)
        self.limite = limite
        self.limite_saques = limite_saques
        self.saques_realizados = 0

    def sacar(self, valor: float):
        saldo_disponivel = self._saldo + self.limite

        if valor <= 0:
            raise ValueError("Valor de saque inválido.")

        if self.saques_realizados >= self.limite_saques:
            raise ValueError("Limite diário de saques atingido.")

        if valor > saldo_disponivel:
            raise ValueError("Saldo insuficiente, incluindo limite.")

        self._saldo -= valor
        self.saques_realizados += 1
        self.historico.adicionar(f"Saque de R${valor:.2f} (Conta Corrente)")

class Transacao(ABC):
    def __init__(self, valor: float):
        self.valor = valor

    @abstractmethod
    def executar(self, conta: Conta):
        pass


class Deposito(Transacao):
    def executar(self, conta: Conta):
        conta.depositar(self.valor)

class Saque(Transacao):
    def executar(self, conta: Conta):
        conta.sacar(self.valor)


class PessoaFisica(Cliente):
    def __init__(self, endereco: str, cpf: str):
        super().__init__(endereco)
        self.cpf = cpf

class Historico:
    def __init__(self):
        self.transacoes: List[str] = []

    def adicionar(self, descricao: str):
        registro = f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} - {descricao}"
        self.transacoes.append(registro)

    def listar(self):
        return self.transacoes
