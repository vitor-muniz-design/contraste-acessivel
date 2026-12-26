from contraste import avaliar, hex_para_rgb, razao_contraste

def test_hex_curto():
    assert hex_para_rgb("#ABC") == (170, 187, 204)

def test_preto_e_branco():
    assert round(razao_contraste("#000000", "#FFFFFF"), 2) == 21.0

def test_avaliacao_aprovada():
    resultado = avaliar("#111111", "#FFFFFF")
    assert resultado["texto_normal_aa"] is True
    assert resultado["texto_normal_aaa"] is True
