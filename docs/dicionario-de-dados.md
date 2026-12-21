# Dicionário de dados

## Cidade

- `cidade` é o nome oficial do Município.
- `uf` é a sigla do estado.
- `codigo_ibge` é o código do Município no IBGE.
- `mandato_inicio` e `mandato_fim` delimitam o recorte analisado.
- `data_coleta` é a data em que os dados foram conferidos nas fontes.

## Vereador

- `id` é um identificador estável criado pelo projeto.
- `nome_completo` é o nome oficial.
- `nome_urna` é o nome usado na eleição e na comunicação pública.
- `partido` é a sigla partidária no recorte.
- `cargo_mesa` é Presidente, Vice Presidente, secretário ou vazio.
- `situacao` é titular, suplente em exercício, licenciado ou outra situação oficial.
- `inicio_exercicio` e `fim_exercicio` marcam o período efetivo quando a fonte entrega.
- `votos` é a votação oficial da eleição.
- `foto_url` é o endereço da foto oficial ou o caminho local autorizado.
- `ficha_url` é o endereço da ficha oficial.

## Proposta

- `id_oficial` é o identificador na fonte da Câmara.
- `tipo` é projeto de lei, indicação, requerimento, moção ou outro tipo oficial.
- `categoria` é a classe do projeto, como pedido de bairro, pergunta e cobrança, homenagem, proposta de lei ou outro.
- `numero` e `ano` identificam o documento.
- `autor_id` aponta para o vereador autor.
- `coautores` lista os demais autores quando existirem.
- `ementa` resume o objeto com as palavras da fonte ou com resumo fiel.
- `tema_principal` e `tema_secundario` seguem os eixos do gráfico aranha ou a classe simbólica.
- `andamento` registra a situação oficial na data de coleta.
- `resultado` registra aprovação, rejeição, arquivamento, veto, sanção, promulgação ou pendência.
- `fonte_url` aponta para o documento oficial.

## Lei

- `projeto_id` liga a lei ao projeto que a originou.
- `numero_lei` e `data_lei` identificam a norma.
- `vigente` indica se a lei estava vigente na data de coleta.
- `efeito` é benefício direto, estrutural, simbólica, restritiva ou interna.
- `regulamentacao` indica se exigia regulamentação e se ela foi localizada.
- `alcance`, `duracao`, `obrigacao` e `execucao` são as notas da régua de impacto.
- `impacto_total` é a soma das notas da régua.

## Gasto do mandato

- `subsidio_mensal` é o valor oficial no período.
- `assessor_custo` reúne salário e encargos localizados do assessor.
- `viagens_total` soma diárias, adiantamentos e gastos de viagem atribuídos ao mandato.
- `cursos_total` soma cursos, congressos, passagens e hospedagem localizados.
- `verba_gabinete` registra valor oficial ou ausência localizada com fonte.
- `custo_estimado_total` soma os componentes declarados e deve vir acompanhado da fórmula.
- `custo_por_lei_beneficio` divide o custo estimado pelo número de leis de benefício vigente.

## Contrato

- `orgao` é Prefeitura, Câmara, autarquia, fundação ou outro órgão.
- `secretaria` é a pasta responsável quando a fonte entrega.
- `area` segue os temas do projeto.
- `empresa` e `cnpj` identificam o prestador.
- `objeto` descreve o serviço ou bem em linguagem simples e fiel.
- `modalidade` é pregão, dispensa, inexigibilidade, credenciamento, contrato de gestão ou outra forma oficial.
- `valor_inicial`, `aditivos_valor` e `valor_atual` separam a evolução do contrato.
- `valor_empenhado`, `valor_liquidado` e `valor_pago` só entram quando a fonte entrega.
- `vigencia_inicio` e `vigencia_fim` marcam o prazo.
- `situacao` é vigente, vencido, encerrado, rescindido ou outra situação oficial.
- `prestacao_contas` é aprovada, aprovada com ressalva, julgada irregular, localizada ou não localizada.
- `fiscalizacao_vereadores` lista requerimentos e respostas ligados ao contrato, à empresa ou à área.

## Conta da cidade

- `exercicio` é o ano analisado.
- `processo_tce` identifica o processo no Tribunal de Contas.
- `parecer_previo` resume a posição do Tribunal sobre as contas do prefeito.
- `julgamento_camara` resume a decisão da Câmara.
- `votos_vereadores` registra o voto quando a ata entrega.
- `relatorios_federais` lista entregas no Siconfi e sistemas de ministérios.
- `apontamentos` resume achados oficiais sem transformar apontamento em condenação.

## Demanda registrada

- `tema` segue os eixos do gráfico aranha.
- `componente` é consulta pública, ouvidoria, pedido, repetição, tribunal, fila ou audiência.
- `quantidade` é o valor bruto do sinal.
- `unidade` explica se são menções, manifestações, pedidos, pessoas em fila ou outra medida.
- `peso` é o peso publicado do componente no índice.
- `indice` é o valor normalizado usado no gráfico.
- `confianca` resume qualidade, tamanho e comparabilidade da fonte.
