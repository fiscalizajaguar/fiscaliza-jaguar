# Scripts

Esta pasta traz apenas um validador simples do arquivo de configuração da cidade. Não há automação de coleta nesta versão. Coleta de Câmara, Prefeitura, Tribunal de Contas, Siconfi e Portal Nacional de Contratações Públicas continua manual ou feita por ferramenta própria de cada cidade, sempre com conferência humana da classificação.

Para validar o exemplo, rode o comando a partir da raiz do repositório.

```bash
python3 scripts/validar_config.py template/config.cidade.example.json
```

O validador confere se o JSON abre, se as áreas principais existem, se os pesos do ranking somam cem e se há pelo menos um vereador no exemplo. Ele não confere se os dados da cidade estão certos. Verdade do dado continua dependendo da fonte oficial e da revisão de quem publica.
