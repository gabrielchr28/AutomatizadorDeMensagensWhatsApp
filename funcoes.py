def carregar_lista(arq):
    try:
        a = open(arq, 'r')
        a = a.read()
        a = a.split('\n')
        return a
    except:
        return 'ERRO'
    
def texto():
    mensagem = mensagem = (
        "SUA"
        "MENSAGEM"
        "AQUI"
    )



    return mensagem