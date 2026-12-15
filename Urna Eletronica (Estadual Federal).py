# URNA ELETRONICA ESTADUAL/FEDERAL

class Candidato:
    def __init__(self, nome, partido, numero):
        self.nome = nome
        self.partido = partido
        self.numero = numero
        self.votos = 0

    def ReceberVoto(self):
        self.votos += 1

    def ExibirDados(self):
        print(f"Candidato: {self.nome}")
        print(f"Partido: {self.partido}")


class CandidatoDepFederal(Candidato):
    pass

class CandidatoDepEstadual(Candidato):
    pass

class CandidatoSenador(Candidato):
    def __init__(self, nome, partido, suplenteA, suplenteB, numero):
        super().__init__(nome, partido, numero)
        self.suplenteA = suplenteA
        self.suplenteB = suplenteB

    def ExibirDados(self):
            super().ExibirDados()
            print(f"1° Suplente: {self.suplenteA}")
            print(f"2° Suplente: {self.suplenteB}")

class CandidatoGovernador(Candidato):
    def __init__(self, nome, partido, vice, numero):
        super().__init__(nome, partido, numero)
        self.vice = vice

    def ExibirDados(self):
        super().ExibirDados()
        print(f"Vice: {self.vice}")

class CandidatoPresidente(CandidatoGovernador):
    pass

# Instanciação direta nas listas 
lista_DeputadosFederais = [
    CandidatoDepFederal("Rodolfo Torres", "Movimento Data Base (MDB)", 1522),
    CandidatoDepFederal("Vitor Pesnke", "CILADANIA", 2332),
    CandidatoDepFederal("Arthur Valença", "AVALANCHE", 7000),
    CandidatoDepFederal("Beatriz Montenegro", "Partido da Sociedade Dormida (PSD)", 5500),
    CandidatoDepFederal("Caio Alencar", "Partido Social do Kasino (PSK)", 8724),
    CandidatoDepFederal("Daniela Vasconcelos", "CILADANIA", 2300),
    CandidatoDepFederal("Eduardo Mascarenhas", "Movimento Data Base (MDB)", 1515),
    CandidatoDepFederal("Fernanda Cavalcanti", "Movimento Data Base (MDB)", 1560),
    CandidatoDepFederal("Gabriel Peixoto", "Partido do Liberalismo (PL)", 2222),
    CandidatoDepFederal("Helena Bittencourt", "Partido da Sociedade Bananeira (PSB)", 4040),
    CandidatoDepFederal("Igor Nogueira", "Partido da Tesla (PT)", 1300),
    CandidatoDepFederal("Juliana Tavares", "Partido Social do Kasino", 8750),
    CandidatoDepFederal("Lucas Fisiculturista", "Partido do Liberalismo (PL)", 2240),
    CandidatoDepFederal("Mariana Medeiros","MISTÃO", 1400),
    CandidatoDepFederal("Nicolas Paiva", "Demografia Cristã (DC)", 2700),
    CandidatoDepFederal("Olívia da Esgrima", "Partido do Progressismo (PP)", 1101),
    CandidatoDepFederal("Paulo Henrique Rezende", "Partido da Sociedade Dormida (PSD)", 5555),
    CandidatoDepFederal("Renata Ferraresi", "Partido do Progressismo (PP)", 1122),
    CandidatoDepFederal("Samuel Prado", "MISTÃO", 1444),
    CandidatoDepFederal("Tatiana Diniz", "AVALANCHE", 7030),
    CandidatoDepFederal("Ulisses Bar do Ronaldo", "Partido do Liberalismo (PL)", 2215),
    CandidatoDepFederal("Valéria Cordeiro", "CILADANIA", 2330),
    CandidatoDepFederal("Wagner Meireles", "Partido da Tesla (PT)", 1330),
    CandidatoDepFederal("Yasmin Magalhães", "Partido da Tesla (PT)", 1345),
    CandidatoDepFederal("Zeca Barreto de Toledo", "Movimento Data Base (MDB)", 1525),
    CandidatoDepFederal("Professor Luís de Vaz", "Partido da Sociedade Bananeira (PSB)", 4044)
]

lista_DeputadosEstaduais = [
    CandidatoDepEstadual("Pedro Cardoso Sousa", "Partido dos Dentes Tortos (PDT)", 12888),
    CandidatoDepEstadual("Doutora Alice Fontes", "Partido dos Progressistas (PP)", 11500),
    CandidatoDepEstadual("Bernardo Lacerda", "Partido dos Dentes Tortos (PDT)", 12555),
    CandidatoDepEstadual("Camila Pacheco", "MISTÃO", 14040),
    CandidatoDepEstadual("Diego Arruda", "AVALANCHE", 70234),
    CandidatoDepEstadual("Bióloga Elisa Guimarães", "Partido Verdette (PV)", 43300),
    CandidatoDepEstadual("Fábio Mendes", "Partido do Liberalismo (PL)", 22770),
    CandidatoDepEstadual("Giovanna Teixeira", "Partido da Sociedade Bananeira (PSB)", 40440),
    CandidatoDepEstadual("Henrique Goulart", "Partido da Sociedade Bananeira (PSB)", 40700),
    CandidatoDepEstadual("Isabela Muniz", "Partido do Liberalismo (PL)", 22650),
    CandidatoDepEstadual("João Pedro Linhares", "Partido dos Progressistas (PP)", 11123),
    CandidatoDepEstadual("Larissa Drummond", "MISTÃO", 14125),
    CandidatoDepEstadual("Matheus Rangel", "Movimento Data Base (MDB)", 15000),
    CandidatoDepEstadual("Arquiteta Natália Coelho", "CILADANIA", 23600),
    CandidatoDepEstadual("Otávio Coutinho", "UNIÃO BURGUESA (UB)", 44354),
    CandidatoDepEstadual("Patrícia Xavier", "Partido da Tesla (PT)", 13580),
    CandidatoDepEstadual("Rafael Dorneles", "Partido Social do Kasino (PSK)", 87110),
    CandidatoDepEstadual("Sofia Maciel", "Movimento Data Base (MDB)", 15250),
    CandidatoDepEstadual("Thiago dos Salgados", "CILADANIA", 23330),
    CandidatoDepEstadual("Úrsula Aguiar", "Partido da Tesla (PT)", 13220),
    CandidatoDepEstadual("Vinícius Brandão", "MISTÃO", 14850),
    CandidatoDepEstadual("Wesley Teles", "Partido da Sociedade Dinamarca-Brasil (PSDB)", 45741),
    CandidatoDepEstadual("Xênia Furtado", "Partido Verdette (PV)", 43100),
    CandidatoDepEstadual("Yuri Pedrosa", "Movimento Data Base (MDB)", 15950),
    CandidatoDepEstadual("Zilda Moreira", "Partido da Sociedade Dinamarca-Brasil (PSDB)", 45004),
    CandidatoDepEstadual("Paulão Ieié da Concesionária", "Partido do Liberalismo (PL)", 22900)
]

lista_Senadores = [
    CandidatoSenador("Pereira Costa", "Partido da Sociedade Dormida (PSD)", "Ricardo Podolski", "Sergio Lopes", 550),
    CandidatoSenador("Carlos Rodrigo Livakovic", "Partido Master Brasiliense (PMB)", "Cezar Campos", "Pedro Samuel Amaral", 677),
    CandidatoSenador("Maicon Francisco Costa", "Movimento Data Base (MDB)", "Samira Pontes", "Léo Santos", 155),
    CandidatoSenador("Engenheiro Osmar", "MISTÃO", "Geraldo Moura", "Gustavo Alcântara", 144),
    CandidatoSenador("Mariana Helena", "Partido do Progressismo (PP)", "Maria Leônida", "Flávio Perez", 110),
    CandidatoSenador("Ben Moretto", "AVALANCHE", "Assis Pedrosa", "Lucas Heleno", 700),
    CandidatoSenador("Luísa Taís Cerrado", "UNIÃO BURGUESA (UB)", "Ricardo Kempes", "Márcio Ospina", 444)
]

lista_Governadores = [
    CandidatoGovernador("Rafael Fogaça", "Partido do Liberalismo (PL)", "Vicente Omar", 22),
    CandidatoGovernador("Érico Vinicius", "Partido Social do Kasino (PSK)", "Caetano Lins", 87),
    CandidatoGovernador("Fátima Bilinski", "MISTÃO", "Léa Andrada", 14),
    CandidatoGovernador("Álvaro Diógnes", "Partido Master Brasiliense (PMB)", "Ronald Mário", 67),
    CandidatoGovernador("Johnatan César", "Partido da Tesla (PT)", "Leonídio Ruy", 13),
    CandidatoGovernador("Lorena Young", "Movimento Data Base (MDB)", "Carlos Rodrigo Meirelles", 15)
]

lista_Presidentes = [
    CandidatoPresidente("Rodrigo Diguinho", "Demografia Cristã (DC)", "Waldemar de Oliveira", 27),
    CandidatoPresidente("Hans Schweitzer", "Movimento Data Base (MDB)", "Delegado Hélio Sapopema", 15),
    CandidatoPresidente("Harold Simpson", "Partido Social do Kasino (PSK)", "Plínio Álvares", 87),
    CandidatoPresidente("Luís Antônio Gerard", "Partido da Sociedade Bananeira (PSB)", "Paloma Vitória", 40),
    CandidatoPresidente("Henrique Alborghetti", "Partido do Liberalismo (PL)", "Lorenzo Liuzzi", 22),
    CandidatoPresidente("Desembargadora Solange Rodrigues", "Partido Colunista Brasileiro (PCB)", "Vitório Lemes", 21),
    CandidatoPresidente("Liam Pereira", "Partido da Sociedade Dormida (PSD)", "Alberto Luís Gouveia", 55),
    CandidatoPresidente("Fabiano Clemente", "Partido da Tesla (PT)", "Juca Moreira", 13),
    CandidatoPresidente("Rebecca Meira", "AVALANCHE", "Otávio Machado", 70)
]


class UrnaEletronica:
    def __init__(self, lista_DeputadosFederais, lista_DeputadosEstaduais, lista_Senadores, lista_Governadores, lista_Presidentes, senhaUrna):
        self.lista_DeputadosFederais = lista_DeputadosFederais
        self.lista_DeputadosEstaduais = lista_DeputadosEstaduais
        self.lista_Senadores = lista_Senadores
        self.lista_Governadores = lista_Governadores
        self.lista_Presidentes = lista_Presidentes
        self.senhaUrna = senhaUrna
        self.total_Eleitores = 0
        self.votos_Descartados = {
            "brancoDf": 0,
            "nuloDf": 0,
            "brancoDe": 0,
            "nuloDe": 0,
            "brancoSen": 0,
            "nuloSen": 0,
            "brancoGov": 0,
            "nuloGov": 0,
            "brancoPre": 0,
            "nuloPre": 0
        }

    # Centraliza a confirmação de voto (evita repetição de código)
    def ConfirmarVoto(self):
        while True:
            confirmar = input("\nCONFIRMAR? (Digite SIM para confirmar ou NAO para corrigir): ").strip().upper()
            if confirmar == "SIM" or confirmar == "S":
                return True
            elif confirmar == "NAO" or confirmar == "NÃO" or confirmar == "N":
                print("Voto cancelado. Digite novamente.")
                return False
            else:
                print("Opção inválida! Digite SIM ou NAO.")

    # Método unificado para votar em qualquer cargo
    def ProcessarVoto(self, titulo, lista_candidatos, chave_branco, chave_nulo):
        while True:
            print(f"\n--- {titulo} ---")
            digitarNum = input("Digite o número do candidato (ou BRANCO): ").strip().upper()

            if digitarNum == "":
                print("Nenhum valor digitado. Tente novamente.")
                continue

            if digitarNum == "BRANCO":
                print("VOTO EM BRANCO")
                if self.ConfirmarVoto():
                    self.votos_Descartados[chave_branco] += 1
                    break
            else:
                encontrou = False
                for candidato in lista_candidatos:
                    if str(candidato.numero) == digitarNum:
                        candidato.ExibirDados()
                        encontrou = True
                        if self.ConfirmarVoto():
                            candidato.ReceberVoto()
                            return
                        break

                if not encontrou:
                    print("NÚMERO INEXISTENTE - VOTO NULO")
                    if self.ConfirmarVoto():
                        self.votos_Descartados[chave_nulo] += 1
                        break

    # Exibe a cola de candidatos para facilitar testes
    def ListarCandidatos(self):
        print("\n" + "=" * 40)
        print("        CANDIDATOS A DEPUTADO FEDERAL")
        print("=" * 40)
        for Df in self.lista_DeputadosFederais:
            print(f"[{Df.numero}] {Df.nome} - {Df.partido}")

        print("\n" + "=" * 40)
        print("        CANDIDATOS A DEPUTADO ESTADUAL")
        print("=" * 40)
        for De in self.lista_DeputadosEstaduais:
            print(f"[{De.numero}] {De.nome} - {De.partido}")

        print("\n" + "=" * 40)
        print("        CANDIDATOS A SENADOR")
        print("=" * 40)
        for Sen in self.lista_Senadores:
            print(f"[{Sen.numero}] {Sen.nome} - {Sen.partido}")

        print("\n" + "=" * 40)
        print("        CANDIDATOS A GOVERNADOR")
        print("=" * 40)
        for Gov in self.lista_Governadores:
            print(f"[{Gov.numero}] {Gov.nome} - {Gov.partido} (Vice: {Gov.vice})")

        print("\n" + "=" * 40)
        print("        CANDIDATOS A PRESIDENTE")
        print("=" * 40)
        for Pre in self.lista_Presidentes:
            print(f"[{Pre.numero}] {Pre.nome} - {Pre.partido} (Vice: {Pre.vice})")

    # Calcula vencedor ou empate usando apenas laços básicos
    def ExibirResultadoCargo(self, titulo, lista_candidatos, chave_branco, chave_nulo):
        print(f"\n--     {titulo}      --")
        votos_validos = 0
        maior_voto = 0
        vencedores = []

        for candidato in lista_candidatos:
            print(f"Candidato: {candidato.nome} ({candidato.partido}): {candidato.votos} votos")
            votos_validos += candidato.votos

            if candidato.votos > maior_voto:
                maior_voto = candidato.votos
                vencedores = [candidato.nome]
            elif candidato.votos == maior_voto and maior_voto > 0:
                vencedores.append(candidato.nome)

        print(f"\nVotos Válidos: {votos_validos}")
        print(f"Brancos: {self.votos_Descartados[chave_branco]} votos")
        print(f"Nulos: {self.votos_Descartados[chave_nulo]} votos")

        if maior_voto == 0:
            print("Resultado: Nenhum voto válido registrado.")
        elif len(vencedores) == 1:
            print(f"ELEITO / MAIS VOTADO: {vencedores[0]} com {maior_voto} votos!")
        else:
            print(f"EMPATE ({maior_voto} votos): " + ", ".join(vencedores))

        print("#" * 40)

    def ApuracaoVotos(self):
        print("\n" + "#" * 40)
        print("         APURAÇÃO DOS VOTOS")
        print(f"   Total de eleitores que votaram: {self.total_Eleitores}")
        print("#" * 40)

        self.ExibirResultadoCargo("DEPUTADO FEDERAL", self.lista_DeputadosFederais, "brancoDf", "nuloDf")
        self.ExibirResultadoCargo("DEPUTADO ESTADUAL", self.lista_DeputadosEstaduais, "brancoDe", "nuloDe")
        self.ExibirResultadoCargo("SENADOR", self.lista_Senadores, "brancoSen", "nuloSen")
        self.ExibirResultadoCargo("GOVERNADOR", self.lista_Governadores, "brancoGov", "nuloGov")
        self.ExibirResultadoCargo("PRESIDENTE", self.lista_Presidentes, "brancoPre", "nuloPre")

    def iniciarVotacao(self):
        while True:
            print("\n" + "=" * 40)
            print("           JUSTIÇA ELEITORAL")
            print("=" * 40)
            print("1 - Iniciar Nova Votação")
            print("2 - Consultar Lista de Candidatos")
            print("3 - Encerrar Votação (Área do Mesário)")

            opcao = input("Escolha uma opção: ").strip()

            if opcao == "1":
                



                self.ProcessarVoto("DEPUTADO FEDERAL", self.lista_DeputadosFederais, "brancoDf", "nuloDf")
                self.ProcessarVoto("DEPUTADO ESTADUAL", self.lista_DeputadosEstaduais, "brancoDe", "nuloDe")
                self.ProcessarVoto("SENADOR", self.lista_Senadores, "brancoSen", "nuloSen")
                self.ProcessarVoto("GOVERNADOR", self.lista_Governadores, "brancoGov", "nuloGov")
                self.ProcessarVoto("PRESIDENTE", self.lista_Presidentes, "brancoPre", "nuloPre")
                self.total_Eleitores += 1
                print("\nFIM\n")

            elif opcao == "2":
                self.ListarCandidatos()

            elif opcao == "3":
                digiSenha = input("Digite a senha da urna: ").strip()
                if digiSenha == self.senhaUrna:
                    self.ApuracaoVotos()
                    break
                else:
                    print("Senha incorreta! Tente novamente.\n")

            else:
                print("\nOpção Inválida! Digite 1, 2 ou 3.\n")


# Iniciando a urna:
urna = UrnaEletronica(lista_DeputadosFederais, lista_DeputadosEstaduais, lista_Senadores, lista_Governadores, lista_Presidentes, "40028922")
urna.iniciarVotacao()