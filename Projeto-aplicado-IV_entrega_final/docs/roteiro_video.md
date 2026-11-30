# Roteiro do vídeo de apresentação (≈ 8–9 min)

Projeto Aplicado IV — Análise de séries temporais da criminalidade no RJ. Um slide por bloco; o texto é a fala sugerida (as mesmas notas estão nos slides).

## Slide 1 — Análise de séries temporais da criminalidade no estado do Rio de Janeiro  (~26 s)

Olá, somos Luiz, Igor e Pedro, e este é o nosso projeto final de Projeto Aplicado IV: uma análise de séries temporais da criminalidade no estado do Rio de Janeiro, com dados públicos do Instituto de Segurança Pública, à luz do ODS 16. Em cerca de oito minutos vamos apresentar o problema, os dados, o método, os resultados e uma análise crítica do trabalho.

## Slide 2 — Como a criminalidade no RJ evoluiu, e que padrões podemos identificar e projetar?  (~36 s)

O problema que escolhemos é entender como a criminalidade no estado do Rio de Janeiro evoluiu ao longo do tempo e quais padrões, tendências e sazonalidades podemos identificar e projetar. O tema se liga ao ODS 16, que tem como meta reduzir a violência e as mortes relacionadas. O Rio tem taxas de mortes violentas acima da média nacional e uma série pública desde 2003, que atravessa as UPPs, a crise fiscal e a pandemia. O resultado serve de apoio a gestores de segurança, a formuladores de políticas e à sociedade.

## Slide 3 — ISP-RJ: série mensal por delegacia, jan/2003 a out/2026  (~34 s)

Usamos a base BaseDPEvolucaoMensalCisp, do ISP-RJ. Na versão desta entrega são 38.547 registros, 286 meses, de janeiro de 2003 a outubro de 2026, e 138 delegacias. No tratamento não encontramos duplicatas nem valores negativos, e os indicadores principais não têm ausentes. Os ausentes que existem são estruturais: feminicídio só existe desde outubro de 2024 e os indicadores de bicicleta desde 2014, por isso ficaram fora. Também corrigimos o rótulo Grande Niterói, que aparecia com duas codificações de caracteres. Depois agregamos tudo em séries estaduais e regionais.

## Slide 4 — O que a literatura já fez, e o que acrescentamos  (~36 s)

Na literatura, Chen e colegas e Cesario e colegas usaram ARIMA para prever crimes. São modelos interpretáveis, mas assumem uma estrutura estável, que é frágil diante de choques como a pandemia. O Prophet, de Taylor e Letham, é mais flexível na tendência. No Rio, Cano e colegas avaliaram o impacto das UPPs. O nosso diferencial é juntar decomposição, detecção de rupturas e previsão no mesmo pipeline, tratar os meses atípicos como intervenções e comparar todos os modelos com uma referência simples, em várias janelas de teste, para medir o ganho real.

## Slide 5 — Pipeline da solução: do CSV ao painel  (~41 s)

Este é o pipeline. Coletamos o CSV, tratamos e agregamos em séries por estado e por região, fazemos a exploração, decompomos com STL e detectamos rupturas, ajustamos os modelos e entregamos a projeção num painel em Streamlit. Três decisões atravessam o trabalho. A série principal é a letalidade violenta estadual, porque se liga diretamente à meta de redução de mortes do ODS 16. A validação é sempre cronológica, e além do teste nos últimos 12 meses usamos validação em origem móvel, com cinco janelas. E os meses atípicos só entram como intervenção quando estão no treino, para não usar informação do futuro.

## Slide 6 — Violência letal caiu à metade; furtos em recorde  (~30 s)

Os dados mostram trajetórias diferentes. A letalidade violenta caiu de 8.054 mortes em 2003 para 3.892 em 2025, cerca de metade, e o homicídio doloso caiu 57%. Os roubos subiram até o pico de 2018 e depois caíram 57,5%. Já os furtos seguem outro caminho: caíram na pandemia, voltaram a crescer, e 2025 é o maior total anual de toda a série. Então a queda da violência letal não vale para todos os crimes.

## Slide 7 — O Interior ficou para trás; a sazonalidade é moderada  (~37 s)

Entre as regiões, a letalidade caiu 74% em Grande Niterói e cerca de 56% na Baixada e na Capital, mas só 18,6% no Interior, que é onde a redução foi menor. A Capital concentra 36% das mortes acumuladas. Na decomposição STL, a tendência domina todas as séries. A sazonalidade é moderada nos crimes contra a vida, com picos em março e janeiro, e quase inexistente nos roubos. Um cuidado metodológico: a correlação negativa forte entre estupro e letalidade some quando usamos as séries diferenciadas, ou seja, ela vinha só de tendências opostas.

## Slide 8 — Sete regimes na letalidade violenta  (~48 s)

Para achar as rupturas, usamos a partição ótima por programação dinâmica, no espírito de Bai e Perron, sobre a série sem sazonalidade, escolhendo o número de quebras pelo BIC. Na letalidade violenta aparecem sete regimes. A média cai de 650 mortes por mês até 2008 para 435 a partir de 2010, período que coincide com o início das UPPs. Volta a subir para 558 a partir de abril de 2016, na época da crise fiscal do estado, e cai de novo em 2020, com a pandemia, até 313 mortes por mês desde julho de 2023. É importante dizer que isso é associação no tempo, não prova de causa. Nos roubos, a ruptura de março de 2020 corta a média pela metade.

## Slide 9 — Do modelo base da Etapa 3 aos refinamentos  (~43 s)

Na modelagem partimos do que a Etapa 3 deixou como próximos passos. A referência é o ingênuo sazonal. O modelo base é o SARIMA com diferenciação sazonal. Testamos o SARIMA sem diferenciação sazonal, porque a sazonalidade é moderada, a versão em log, e a versão com variáveis de intervenção para os três meses atípicos. Também ajustamos o Prophet e uma combinação simples do SARIMA com intervenções e do Prophet. Antes de tudo, confirmamos que o código reproduz a Etapa 3: com a série cortada em setembro de 2026, o ingênuo dá exatamente o mesmo erro e o SARIMA fica a menos de um décimo do valor documentado.

## Slide 10 — Tratar o mês atípico foi decisivo  (~38 s)

No teste dos últimos 12 meses, de novembro de 2025 a outubro de 2026, aparece um resultado importante. O mês atípico de outubro de 2025 ficou no fim do treino. Sem tratamento, o SARIMA base entende esse pico como uma mudança de nível e erra 65 mortes por mês, pior até que o ingênuo. Com o pulso de intervenção, o erro cai para 33,5, e todos os 12 meses ficam dentro do intervalo de 80%. O Prophet erra 31,5, e a combinação dos dois é a melhor, com MAE de 26 e MAPE de 8,7%.

## Slide 11 — Em 5 janelas, a combinação reduz o erro em 31%  (~46 s)

Uma única janela de 12 meses é instável, então repetimos a avaliação em cinco janelas consecutivas de 12 meses, de novembro de 2021 a outubro de 2026, reajustando os modelos antes de cada uma. A ordem se mantém: a combinação tem o menor erro médio, 34,6 mortes por mês, um MAPE de cerca de 10%, e reduz o erro em 31% em relação ao ingênuo e em quase 20% em relação ao SARIMA da Etapa 3. Todos os refinamentos melhoraram o modelo base. Mas nenhum modelo vence sempre: o SARIMA em log é o melhor em três das cinco janelas e falha feio na última, o que mostra o valor de avaliar em várias origens.

## Slide 12 — O ganho se repete nas oito séries avaliadas  (~28 s)

Aplicamos o mesmo protocolo às demais séries: homicídio, roubos, furtos e a letalidade de cada região. Em todas as oito, o melhor modelo é o SARIMA com intervenções ou a combinação, sempre melhor que o ingênuo. Já o Prophet sozinho é instável: perde para o ingênuo em roubos, furtos e Grande Niterói. E Grande Niterói continua difícil, com erro perto de 37%, porque as contagens mensais são pequenas e ruidosas.

## Slide 13 — Projeção para nov/2026 a out/2027  (~37 s)

O produto final tem duas partes. A primeira é a projeção: o melhor modelo, reajustado com toda a série, projeta 3.206 mortes por letalidade violenta entre novembro de 2026 e outubro de 2027, cerca de 9% a menos que nos doze meses anteriores, com o pico esperado em março. A segunda é um painel em Streamlit, onde o gestor escolhe indicador e região e vê a série, a decomposição, os regimes, a comparação de modelos e a projeção. Tudo é gerado pelo notebook, que roda do zero em cerca de dois minutos.

## Slide 14 — O que deu trabalho, e como resolvemos  (~35 s)

Alguns desafios marcaram o projeto. O primeiro foi de qualidade de dados: o rótulo Grande Niterói tinha duas codificações e criava uma região fantasma. O segundo foram os meses atípicos, como o pico de mortes por intervenção policial em outubro de 2025, que distorciam os modelos; resolvemos com variáveis de intervenção, tomando cuidado para não usar informação do futuro. O terceiro foi a instabilidade de avaliar com uma única janela, que resolvemos com a origem móvel. E o quarto foram correlações enganosas, que corrigimos usando séries diferenciadas.

## Slide 15 — Objetivo alcançado, com limites claros  (~46 s)

Para concluir: o objetivo foi alcançado. Descrevemos a evolução da criminalidade, com a violência letal caindo à metade, os furtos em recorde e o Interior ficando para trás. Identificamos regimes associados no tempo às UPPs, à crise fiscal e à pandemia. E construímos um modelo com erro de cerca de 10%, 31% melhor que a referência, entregue num notebook reprodutível e num painel. As limitações são claras: trabalhamos com contagens absolutas, os dados têm subnotificação, as rupturas mostram associação e não causa, as intervenções foram escolhidas depois de olhar os dados, e cinco janelas ainda são poucas. Como melhorias, propomos incluir população para usar taxas, variáveis explicativas, modelos hierárquicos por região e detecção automática de outliers.

## Slide 16 — Obrigado!  (~11 s)

Todo o material está no nosso GitHub: o notebook com o texto e o código, os dados, as tabelas, as figuras e o painel. Obrigado pela atenção.

*Total ≈ 1430 palavras ≈ 9.5 min de fala a 150 palavras/min.*