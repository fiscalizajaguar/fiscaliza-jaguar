# Fiscaliza Jaguar

O mandato, o contrato e a conta da cidade em números oficiais.

Fiscaliza Jaguar é uma página de transparência sobre Jaguariúna, São Paulo. Ela cruza a atribuição constitucional do vereador com a entrega mensurável de cada mandato, os gastos públicos, os contratos e prestadores da cidade, as contas perante o Estado e a Federação e as demandas registradas da população.

A tese do projeto é simples. Vereador não é prefeito. Doar cesta básica não é papel de vereador. Proposta que não dura é palanque eleitoral. O que conta é lei de benefício vigente, fiscalização com resposta, voto em orçamento e contas e entrega que permanece para o cidadão.

A série editorial do projeto se chama **Homenagem ou Trabalho**.

## Ver a página

Endereço público ainda não publicado. Quando o repositório for criado e o GitHub Pages for ativado, o endereço esperado segue o padrão do GitHub Pages do dono do repositório seguido do nome do repositório. Este trecho é um placeholder e deve ser trocado pelo endereço real depois da publicação.

Para abrir localmente, baixe ou clone o repositório e abra o arquivo `index.html` no navegador. Também é possível servir a pasta com um servidor local simples.

```bash
python3 -m http.server 8000
```

Depois abra o endereço local indicado pelo terminal e acesse a página inicial.

## O retrato de Jaguariúna nesta versão

Os dados embutidos no HTML são um retrato datado de 21 de dezembro de 2026. O funil do mandato mostra 62 projetos de lei até 6 leis de benefício vigente, contra 290 homenagens na base reconciliada. O orçamento municipal citado é de R$ 774 milhões. Não foi localizada emenda impositiva individual de vereador. A página traz ranking de entrega, gráfico aranha de temas, impacto e demanda, contratos e prestadores incluindo o caso ASAMAS, contas da cidade perante Estado e Federação e gerador de cards compartilháveis.

Limites declarados nesta versão. O custo do mandato é estimativa parcial sem encargos patronais e terço de férias. Diárias de setembro e outubro de 2026 não foram localizadas. Prestação de contas e valor pago por contrato não foram localizados nas fontes consultadas. Ouvidoria e dimensões do IEG-M ficaram fora do índice de demanda por falta de extração primária comparável. O julgamento final das contas recentes não foi localizado.

## Publicar no GitHub Pages

1. Crie um repositório público no GitHub.
2. Envie todo o conteúdo desta pasta para a branch principal.
3. Abra as configurações do repositório e entre na área de Pages.
4. Escolha publicar a partir da branch principal e da pasta raiz.
5. Aguarde a publicação e troque o placeholder deste README pelo endereço real.
6. Confira a página publicada, os cards, as fotos oficiais e os links de fonte.

O arquivo `.nojekyll` já está incluído para o GitHub Pages servir os arquivos sem processamento do Jekyll.

## Estrutura do repositório

- `index.html` traz a página completa de Jaguariúna com dados embutidos.
- `docs/replicar-na-sua-cidade.md` traz o passo a passo para adaptar o projeto.
- `docs/metodologia.md` traz definições, fórmulas e cuidados de honestidade.
- `docs/fontes-e-coleta.md` traz o checklist de fontes oficiais e campos de coleta.
- `docs/dicionario-de-dados.md` traz o significado de cada campo sugerido.
- `template/config.cidade.example.json` traz os campos que outra cidade precisa trocar.
- `template/checklist-publicacao.md` traz a conferência antes de publicar.
- `dados/README.md` explica onde guardar CSV e JSON coletados.
- `scripts/README.md` explica o validador do arquivo de configuração.
- `LICENCA.md` traz as licenças do código, da documentação e dos dados organizados.

## Fontes oficiais usadas como referência

- [Câmara Municipal de Jaguariúna](https://jaguariuna.sp.leg.br/vereadores)
- [Publicações legislativas da Câmara](https://www.jaguariuna.sp.leg.br/publicacoes?group=legislativo)
- [Lei Orgânica de Jaguariúna](https://jaguariuna.sp.leg.br/publicacoes/lei-organica-do-municipio-de-jaguariuna-atualizada-2024-CsAXAI)
- [Constituição Federal](https://www.planalto.gov.br/ccivil_03/constituicao/constituicao.htm)
- [Portal Nacional de Contratações Públicas](https://pncp.gov.br/)
- [Prefeitura de Jaguariúna](https://www.jaguariuna.sp.gov.br/)

As fotos dos vereadores são carregadas dos arquivos oficiais da Câmara Municipal de Jaguariúna. Isso mantém a página leve, mas cria dependência do servidor oficial. Se o endereço mudar ou o servidor bloquear a exibição externa, as fotos podem falhar e devem ser substituídas por cópias autorizadas ou por iniciais.

A página também carrega a fonte Archivo do Google Fonts e a biblioteca de QR code do cdnjs. Sem internet, o texto e os dados embutidos continuam no arquivo, mas fonte externa, fotos oficiais e QR code podem não carregar.

## Replicar em outra cidade

Comece por [docs/replicar-na-sua-cidade.md](docs/replicar-na-sua-cidade.md). Não troque só o nome da cidade. Colete os dados da sua Câmara, da sua Prefeitura, do Tribunal de Contas do seu estado, do Tesouro Nacional e do Portal Nacional de Contratações Públicas. Declare o que a fonte não entrega. Nunca preencha buraco com estimativa disfarçada de dado.

## Licença

Código sob licença MIT. Documentação e dados organizados pelo projeto sob Creative Commons Atribuição 4.0 Internacional. Fotos, documentos oficiais e materiais de terceiros seguem os direitos dos seus titulares. Veja [LICENCA.md](LICENCA.md).
