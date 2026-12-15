from PySide6.QtWidgets import QApplication

from soldelivery.gui import MainWindow, brand_asset
from soldelivery.store import Store


def test_abertura_demo_sem_atualizador(tmp_path, monkeypatch):
    monkeypatch.setenv("QT_QPA_PLATFORM", "offscreen")
    app = QApplication.instance() or QApplication([])
    store = Store(tmp_path / "demo.sqlite3")
    window = MainWindow(store)
    try:
        window.show()
        app.processEvents()
        assert window.isVisible()
        assert "Sol Delivery" in window.windowTitle()
        assert all("Verificar atualizações" not in sub.text()
                   for action in window.menuBar().actions() if action.menu()
                   for sub in action.menu().actions())
        assert brand_asset("sol-delivery.ico").exists()
    finally:
        window.close()
        store.connection.close()


def test_cabecalho_csv_de_perfil_recebe_o_mesmo_tratamento_de_celulas(tmp_path):
    import csv
    import json
    from soldelivery.exporters import export_csv

    store = Store(tmp_path / "csv-demo.sqlite3")
    profile = tmp_path / "perfil.json"
    out = tmp_path / "saida.csv"
    profile.write_text(json.dumps({"colunas": {"+ Coluna de exemplo": "nome"}}))
    try:
        export_csv(store, 0, out, profile)
        with out.open(encoding="utf-8-sig", newline="") as file:
            assert next(csv.reader(file, delimiter=";")) == ["'+ Coluna de exemplo"]
    finally:
        store.connection.close()
