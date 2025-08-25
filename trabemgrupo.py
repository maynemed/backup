"""Sua equipe de trabalho foi selecionada para criar um aplicativo que atenda a demanda de sua empresa. Sua equipe deve criar um aplicativo que:

Realize o controle de informações de uma clínica.

O programa deverá permitir as recepcionistas entrar no cadastro e permanecer nele enquanto precisarem.

Os dados cadastrados a cada dia de atendimento serão: nome do paciente, idade, nome do médico e especialidade(a clínica atende pediatria e clínicia médica).

Ao final do dia os seguintes relatórios devem ser gerados.
-   Quantidade de pacientes naquele dia
Quantidade de pacientes na clínica médica
Quantidade de pacientes na pediatria

"""
# Mayne, Aryane, Carem, Fabiane

clinico = 0
pediatra = 0


resp = (input("Entrar no Cadastro? Digite S para sim ou qualquer tecla para não - ")).strip().upper()
while resp == "S":
    nome = input("Digite o nome da pessoa: ")
    idade = int (input("Digite a idade do paciente: "))
    medico = input("Digite o nome do médico: ")
    especialidade = input("Digite a especialidade (Clinica Médica ou Pediatria): ")
    if especialidade == 'Clinica Médica':
        clinico += 1
    elif especialidade == 'Pediatria':
        pediatra += 1
    else:
        print("Especialidade inválida, digite Clinica Médica ou Pediatria.")
        continue

    resp = (input("Continuar no Cadastro? Digite S para sim ou qualquer tecla para não - ")).strip().upper()

totalpaciente = clinico + pediatra

print(f"Quantidade de pacientes: {totalpaciente}")
print(f"Quantidade para Clinica Médica: {clinico}")
print(f"Quantidade para Pediatria: {pediatra}")