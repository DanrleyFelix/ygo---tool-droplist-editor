import pytest # type: ignore
from pathlib import Path
from src.external.iso.parsers import WAParser, SLUSParser
from src.external.iso.exporter import export_to_json


DATA_DIR = Path("/caminho/para/seus/arquivos")  

@pytest.fixture
def wa_parser():
    wa_file = DATA_DIR / "WA_MRG.MRG"
    parser = WAParser(wa_file)
    return parser

@pytest.fixture
def slus_parser():
    slus_file = DATA_DIR / "SLUS_014.11"
    parser = SLUSParser(slus_file)
    return parser

def test_load_cards_and_export(wa_parser: WAParser, tmp_path):
    cards = wa_parser.load_cards()
    assert len(cards) > 0, "Nenhuma carta foi carregada"
    
    # Exportar para JSON no tmp_path
    output_file = tmp_path / "cards.json"
    export_to_json(cards, output_file)
    assert output_file.exists()
    print(f"Cards exportados para: {output_file}")

def test_load_duelists_and_export(slus_parser: SLUSParser, tmp_path):
    duelists = slus_parser.load_duelists()
    assert len(duelists) > 0, "Nenhum duelista foi carregado"

    output_file = tmp_path / "duelists.json"
    export_to_json(duelists, output_file)
    assert output_file.exists()
    print(f"Duelists exportados para: {output_file}")
