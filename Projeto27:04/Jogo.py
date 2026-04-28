class jogo:
    def __init__(self, id_jogo, titulo, console, genero, publisher, developer, critic_score, total_vendas, vendas_an, vendas_jp, vendas_eu, outras_vendas, data_lanc):

        self.id_jogo = id_jogo
        self.titulo = titulo
        self.console = console
        self.genero = genero
        self.publisher = publisher
        self.developer = developer
        self.critic_score = critic_score
        self.total_vendas = total_vendas
        self.vendas_an = vendas_an
        self.vendas_jp = vendas_jp
        self.vendas_eu = vendas_eu
        self.outras_vendas = outras_vendas
        self.data_lanc = data_lanc

    def exibir(self):
        print(f"ID: {self.id_jogo}")
        print(f"Título: {self.titulo}")
        print(f"Console: {self.console}")
        print(f"Gênero: {self.genero}")
        print(f"Publisher: {self.publisher}")
        print(f"Developer: {self.developer}")
        print(f"Critic Score: {self.critic_score}")
        print(f"Total Vendas: {self.total_vendas}")
        print(f"Vendas AN: {self.vendas_an}")
        print(f"Vendas JP: {self.vendas_jp}")
        print(f"Vendas EU: {self.vendas_eu}")
        print(f"Outras Vendas: {self.outras_vendas}")
        print(f"Data de Lançamento: {self.data_lanc}")

    def linha_backlog(self):
        return f"{self.id_jogo},{self.titulo},{self.console}"

    def linha_recentes(self):
        return f"{self.id_jogo},{self.titulo},{self.console}"
