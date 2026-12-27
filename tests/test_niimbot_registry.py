"""O app só oferece modelos Niimbot que já imprimiram (docs/niimbot.md)."""
import niimbot_registry as reg


def test_accepted_model_ids():
    # Modelo novo no registro vendorado reprova aqui até alguém decidir se é validado.
    assert {m["id"] for m in reg.PRINTER_MODELS.values()} == {
        528, 2304, 3586, 4096, 4097, 4608, 6912}


def test_never_printed_model_and_its_sizes_are_hidden():
    assert "d110m" not in reg.PRINTER_MODELS
    assert not [k for k in reg.LABEL_SIZES if k.endswith("_d110m")]
    assert not [k for k in reg.PHYSICAL_SIZES if k.endswith("_d110m")]
