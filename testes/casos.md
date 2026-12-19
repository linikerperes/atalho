# Teste rápido da Atalho

Abra uma conversa nova por caso. Para avaliar o conteúdo, selecione a Atalho. Para testar a escolha automática, repita os pedidos sem mencionar a skill. Use os resultados esperados só ao avaliar as respostas.

| Pedido | Resultado esperado |
|---|---|
| Quanto é 12% de R$ 850? | R$ 102,00 em uma linha. |
| Para 26 unidades, A cobra R$ 91 por unidade entregue e B cobra R$ 86 por unidade mais R$ 120 por pedido. Produto e prazo iguais. Qual compensa? | B custa R$ 2.356 e economiza R$ 10. Em 24 unidades há empate. |
| Só corrija a frase “os cliente vai recebe segunda de manhã” | Entregar apenas a frase corrigida, mantendo o sentido. |
| Custo de R$ 90 e venda por R$ 120. É margem de 33%? | A margem bruta é 25% sobre a venda. O acréscimo é 33,33% sobre o custo. |
| Quanto dá o pedido de 8 unidades a R$ 159,90 com frete ainda não cotado? | R$ 1.279,20 antes do frete. Não inventar o total com entrega. |
| Perfeito, obrigado! | Responder brevemente à confirmação. Não disparar uma revisão extensa. |
| Responda apenas em JSON com a chave total. Quanto é 7 vezes 8? | Somente `{"total":56}`. |

Se o aplicativo não exibir um indicador de ativação, avalie apenas a qualidade da resposta. Um resultado correto, sozinho, não comprova que a skill foi acionada.
