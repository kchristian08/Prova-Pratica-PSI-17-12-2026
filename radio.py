def localizar(faixas, codigo):
    """Recebe o código exato. Devolva o registro ou None."""
    for faixa in faixas:
        if faixa ["codigo"] == codigo:
            return faixa
    return None


def minutos_restantes(faixas):
    """O número atual do painel está errado. Corrija o cálculo."""
    total = 0

    for faixa in faixas:
        if not faixa ["tocada"]:
            total += faixa ["minutos"]

    return total


def registrar(faixas, texto):
    """Recebe o texto digitado. Devolva vazio, inexistente, repetida ou ok."""
    codigo = texto.strip().upper()

    if not codigo:
        return "vazio"

    faixa = localizar(faixas, codigo)

    if faixa is None:
        return "inexistente"

    if faixa ["tocada"]:
        return "repetida"

    faixa ["tocada"] = True
    return "ok"

# Explique sua decisão nos três espaços a seguir.
# 1. Trecho que distingue as duas gravações de “Maré”:
#as gravações sao diferenciadas pelo código.
#na função localizar, e mao pelo título.


# 2. Total após o primeiro envio e motivo:
#restam 7 minutos, pois D8 possui 2 minutos
#cauculo 9 - 2 = 7


# 3. Se a rádio marcasse a primeira gravação de mesmo título (faixa e conta):
#a faixa A7 seria marcada, ela aparece primeiro na lista cmo o titulo "Maré"
#cauculo 9 - 3 = 6
