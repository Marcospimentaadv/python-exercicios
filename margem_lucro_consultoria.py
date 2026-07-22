faturamento = 15000
custos = 5000
percentual_imposto = 0.15  # Que equivale a 15%.

imposto = faturamento * percentual_imposto
lucro = faturamento - custos - imposto
margem = lucro / faturamento
print('faturamento:', faturamento)
print('lucro:', lucro)
print('margem de lucro:', margem)

meta_atingida = margem > 0.3
print('Meta atingida:', meta_atingida)
