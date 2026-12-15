# Sol Delivery

Aplicativo desktop para importar cardápios, revisar nomes e preços e exportar produtos conferidos. O banco SQLite guarda lotes localmente. A ficha e os relatórios mantêm a revisão humana como etapa de conferência.

## Executar

Use Python 3.12 e crie um ambiente virtual antes de instalar as dependências.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-dev.txt
python main.py
python -m pytest -q
```

Em um terminal Windows, ative o ambiente com `.venv\Scripts\Activate.ps1`. Para OCR, instale o Tesseract apropriado ao sistema e confirme que o executável está disponível. Use arquivos fictícios no teste. A GUI usa PySide6 e o fluxo local pode ser exercitado com renderização offscreen no Linux.

## Organização

- `soldelivery/importers.py` normaliza a entrada de planilhas e documentos.
- `soldelivery/store.py` persiste o progresso em SQLite.
- `soldelivery/exporters.py` e `soldelivery/pdf_report.py` geram saídas para conferência.
- `data/` contém configuração genérica de exemplo, sem cadastro real.

A consulta manual de um catálogo público depende da URL informada. A edição demonstrativa não verifica atualizações automaticamente, nem distribui instaladores. Os testes do módulo de atualização usam respostas simuladas. O fluxo de OCR e os instaladores Windows exigem validação em plataforma própria.

Código de Matheus Sena, extraído da árvore `Sol-Delivery/` do monorepo Sol. O histórico da edição separada começa com a sanitização. Licença [MIT](LICENSE). As dependências mantêm suas próprias licenças.
