# Simulador de Pré-Fixado

Script CLI em Python para simular o montante bruto e líquido de um investimento de renda fixa pré-fixado com aportes iniciais, aportes mensais e incidência de imposto de renda regressivo sobre o lucro.

## Funcionalidades

- Entrada interativa para aporte inicial, aporte mensal, taxa anual (%) e prazo em meses.
- Conversão da taxa anual efetiva para taxa mensal equivalente: $(1 + i_{\text{anual}})^{1/12} - 1$.
- Cálculo do montante bruto acumulado com aportes recorrentes.
- Aplicação da alíquota regressiva de IR sobre o lucro bruto (22,5%, 20%, 17,5% ou 15%, usando aproximação de 30 dias por mês).
- Exibição do percentual de imposto, montante/rendimento bruto e valor líquido estimado.