from webscrape_dados_inmet import get_inmet_temp_umidade
from pyUFbr.baseuf import ufbr

def validar_municipio(cidade: str, uf: str):
    try:
        municipios = ufbr.list_cidades(uf.upper())
        return cidade.lower() in [m.lower() for m in municipios]
    except:
        return False

def menu():
    print("=" * 40)
    print("CONSULTA INMET - TEMPERATURA E UMIDADE")
    print("=" * 40)

    while True:
        try:
            cidade = input("\nDigite o município: ").strip()
            if not cidade:
                print("Cidade não pode ser vazia.")
                continue

            uf = input("Digite a sigla do estado (UF): ").strip().upper()
            if len(uf) != 2:
                print("UF inválida. Use 2 letras (ex: SP, AM, PR).")
                continue

            if not validar_municipio(cidade, uf):
                print("Município ou UF inválido. Tente novamente.")
                continue

            print("\n Buscando dados...\n")

            data = get_inmet_temp_umidade(cidade, uf)

            print("Resultado:")
            print(data)

        except Exception as e:
            print(f"\n Erro: {e}")

        # continuar ou sair
        opcao = input("\nDeseja consultar outra cidade? (s/n): ").strip().lower()
        if opcao != "s":
            print("\n Encerrando")
            break


if __name__ == "__main__":
    menu()