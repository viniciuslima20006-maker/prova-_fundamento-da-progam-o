from paciente_particular import PacienteParticular
from paciente_convenio import PacienteConvenio

# Paciente Particular
paciente1 = PacienteParticular(
    "fred guees",
    "15/03/1998",
    "123.456.789-00",
    "(11)99349-2939",
    "O+",
    "P001",
    "Pix",
    0.10
)

print("PACIENTE PARTICULAR")
paciente1.exibir_informacoes(True)

paciente1.registrar_atendimento("Consulta", 200)

valor = paciente1.calcular_valor_final(200, 50)
print(f"Valor final da consulta: R$ {valor:.2f}")

print("\n---------------------------\n")

# Paciente Convênio
paciente2 = PacienteConvenio(
    "German Cano",
    "20/10/1995",
    "987.654.321-00",
    "(21)94248-2222",
    "A+",
    "P002",
    "Unimed",
    "123456789"
)

print("PACIENTE CONVÊNIO")
paciente2.exibir_informacoes(True)

paciente2.registrar_atendimento("Exame", 350)

paciente2.registrar_autorizacao("Ressonancia", 0)