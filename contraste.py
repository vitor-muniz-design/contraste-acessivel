"""Verificador de contraste de cores seguindo as diretrizes WCAG 2.1."""

def hex_para_rgb(cor: str) -> tuple[int, int, int]:
    cor = cor.strip().lstrip("#")
    if len(cor) == 3:
        cor = "".join(c * 2 for c in cor)
    if len(cor) != 6:
        raise ValueError("Use uma cor hexadecimal como #1A2B3C ou #ABC.")
    return tuple(int(cor[i:i + 2], 16) for i in (0, 2, 4))

def luminancia_relativa(rgb: tuple[int, int, int]) -> float:
    canais = []
    for valor in rgb:
        canal = valor / 255
        canais.append(canal / 12.92 if canal <= 0.03928 else ((canal + 0.055) / 1.055) ** 2.4)
    r, g, b = canais
    return 0.2126 * r + 0.7152 * g + 0.0722 * b

def razao_contraste(cor1: str, cor2: str) -> float:
    lum1 = luminancia_relativa(hex_para_rgb(cor1))
    lum2 = luminancia_relativa(hex_para_rgb(cor2))
    clara, escura = max(lum1, lum2), min(lum1, lum2)
    return (clara + 0.05) / (escura + 0.05)

def avaliar(cor_texto: str, cor_fundo: str) -> dict:
    razao = razao_contraste(cor_texto, cor_fundo)
    return {
        "razao": round(razao, 2),
        "texto_normal_aa": razao >= 4.5,
        "texto_grande_aa": razao >= 3.0,
        "texto_normal_aaa": razao >= 7.0,
    }

if __name__ == "__main__":
    texto = input("Cor do texto (ex.: #111111): ")
    fundo = input("Cor do fundo (ex.: #FFFFFF): ")
    resultado = avaliar(texto, fundo)
    print(f"\nContraste: {resultado['razao']}:1")
    print("Texto normal AA:", "aprovado" if resultado["texto_normal_aa"] else "reprovado")
    print("Texto grande AA:", "aprovado" if resultado["texto_grande_aa"] else "reprovado")
    print("Texto normal AAA:", "aprovado" if resultado["texto_normal_aaa"] else "reprovado")
