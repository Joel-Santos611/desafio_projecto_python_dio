

from conta_bancaria import ContaCorrente, Deposito, PessoaFisica, Saque


cliente = PessoaFisica("Rua Central, 123", "123.456.789-00")
conta = ContaCorrente(numero=1, agencia="0001", cliente=cliente)

deposito = Deposito(1000)
deposito.executar(conta)

saque = Saque(200)
saque.executar(conta)

print("Saldo atual:", conta.saldo)
print("Histórico:")
for t in conta.historico.listar():
    print(t)
