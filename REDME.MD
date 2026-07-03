# Sistema de Gestão de Pacientes

## Descrição do projeto


O sistema representa uma clínica médica que cadastra dois tipos de pacientes:

 Pacientes particulares, que pagam diretamente pelo atendimento.
 Pacientes por convênio, que utilizam plano de saúde.

Cada tipo possui características próprias, mas os dois herdam informações da classe Paciente.

---

## Classes implementadas

### Classe Paciente

É a classe base do sistema.

### Atributos

 nome
 data_nascimento
 cpf
 telefone
 tipo_sanguineo
 numero_prontuario

### Métodos

 registrar_atendimento(tipo, custo)
 exibir_informacoes(detalhado)



### Classe PacienteParticular

Herda da classe Paciente.

### Atributos

 forma_pagamento
 desconto_fidelidade

### Métodos

 calcular_valor_final(valor_consulta, taxa_urgencia)
 exibir_informacoes(detalhado)

---

### Classe PacienteConvenio

Herda da classe Paciente.

### Atributos

 nome_convenio
numero_carteirinha

### Métodos

 registrar_autorizacao(procedimento, valor_glosa)
exibir_informacoes(detalhado)



## Exemplo de execução


PACIENTE PARTICULAR

Nome: João Silva
Data de nascimento: 15/03/1998
CPF: 123.456.789-00
Telefone: (11)99999-1111
Tipo sanguíneo: O+
Número do prontuário: P001
Forma de pagamento: Pix
Desconto fidelidade: 10%

Paciente João Silva realizou um atendimento do tipo Consulta.
Custo do atendimento: R$ 200.00

Valor final da consulta: R$ 230.00

------------------------------------

PACIENTE CONVÊNIO

Nome: Maria Oliveira
Data de nascimento: 20/10/1995
CPF: 987.654.321-00
Telefone: (11)98888-2222
Tipo sanguíneo: A+
Número do prontuário: P002
Convênio: Unimed
Carteirinha: 123456789

Paciente Maria Oliveira realizou um atendimento do tipo Exame.
Custo do atendimento: R$ 350.00

Procedimento autorizado: Ressonância Magnética
Valor da glosa: R$ 0.00
```

---

## Aluno

**Nome:** Vinicius Lima