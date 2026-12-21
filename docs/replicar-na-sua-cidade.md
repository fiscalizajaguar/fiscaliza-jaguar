# Replicar na sua cidade

Este guia mostra como transformar o Fiscaliza Jaguar em uma página de transparência da sua cidade sem copiar os dados de Jaguariúna e sem inventar número.

## 1. Defina o recorte

Escolha a cidade, o mandato analisado, a data de corte da coleta e o nome do projeto. Mantenha a tese central se ela fizer sentido para você. Vereador legisla sobre interesse local, fiscaliza o Executivo, vota o orçamento e julga as contas do prefeito. Doação pessoal não é atuação parlamentar. Benefício assistencial com dinheiro público é execução do Executivo com critério impessoal.

## 2. Copie a estrutura

Use esta pasta como base. Mantenha `index.html`, `docs`, `template`, `dados`, `scripts`, `.gitignore`, `.nojekyll` e `LICENCA.md`. Troque o nome do projeto, a cidade, a assinatura e todos os dados embutidos.

## 3. Preencha a configuração da cidade

Copie `template/config.cidade.example.json` para um arquivo de trabalho e preencha todos os campos. Valide o arquivo com o script indicado em `scripts/README.md`. A configuração serve como mapa da troca. Ela não alimenta automaticamente o HTML nesta versão.

## 4. Colete a composição da Câmara

Busque na fonte oficial o nome completo, o nome de urna, o partido, o cargo na Mesa, a foto oficial, a ficha oficial, os votos da eleição e a situação de titular ou suplente de cada vereador. Registre a data de posse de suplente quando a fonte entregar. Sem essa data, normalize com nota explicativa e não atribua o mandato inteiro.

## 5. Colete as propostas

Baixe ou consulte as publicações legislativas por autor, tipo, ano e andamento. Separe projeto de lei, indicação ou pedido de bairro, requerimento de informação, requerimento de cobrança, moção, título, denominação e outros. Guarde o link oficial de cada item relevante.

## 6. Monte o funil da lei

Para cada projeto de lei de vereador, registre autoria, coautoria, tema, andamento, aprovação, sanção ou promulgação, número da lei, vigência, revogação, regulamentação e classificação de efeito. Conte lei de benefício vigente separada de lei simbólica, lei restritiva e lei interna.

## 7. Colete gastos do mandato

Busque subsídio, assessor, diárias, viagens, cursos, passagens, hospedagem e verba de gabinete quando existir. Separe valor oficial, valor estimado e custo médio rateado. Se não houver verba de gabinete, diga isso com fonte. Se a transparência não individualizar um gasto, declare a lacuna.

## 8. Colete contratos e prestadores

Use o Portal Nacional de Contratações Públicas, o portal de licitações da Prefeitura, a transparência da Câmara e decisões de tribunais de contas. Para cada contrato relevante, registre empresa, CNPJ, objeto, área, secretaria, modalidade, valor inicial, aditivos, valor atual, vigência, situação, valor pago quando houver e estado da prestação de contas localizada.

## 9. Colete contas da cidade

Registre parecer prévio do Tribunal de Contas do estado, julgamento das contas do prefeito pela Câmara, voto de cada vereador quando a ata entregar, contas da Mesa da Câmara, relatórios do Siconfi, mínimos de saúde e educação, limite de pessoal e obrigações com dinheiro federal e estadual.

## 10. Monte a demanda registrada

Use consulta pública, ouvidoria, pedidos nos bairros, pedidos repetidos, notas do Tribunal de Contas por área, filas documentadas e audiências públicas. Publique os componentes e os pesos. Amostra pequena entra com peso baixo e aviso visível.

## 11. Atualize a página

Substitua os dados embutidos no HTML pelos dados da sua cidade. Atualize título, topo, rodapé, cards, legendas, metodologia, limites e data de coleta. Remova qualquer nome, foto, contrato ou número de Jaguariúna que não pertença ao seu recorte.

## 12. Confira antes de publicar

Siga `template/checklist-publicacao.md`. Teste a página no celular e no computador. Gere um card de cada formato. Clique nos links de fonte. Confira se nenhum número promete mais do que a fonte prova.

## 13. Publique

Envie a pasta para um repositório público e ative o GitHub Pages a partir da branch principal e da pasta raiz. Troque o placeholder do README pelo endereço real depois da publicação.
