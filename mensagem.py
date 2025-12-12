class Mensagem():
    def __init__(self, destinatario, assunto, corpo):
        self.destinatario = destinatario
        self.assunto = assunto
        self.corpo = corpo

    def enviar_mensagem(self):
        pass

class Email(Mensagem):
    def __init__(self, destinatario, assunto, corpo):
        self.destinatario = destinatario
        self.assunto = assunto
        self.corpo = corpo

    def enviar_mensagem(self):
        print(type(self).__name__ + "(" + str(self.destinatario) + ").", "Assunto:", self.assunto)

class SMS(Mensagem):
    def __init__(self, numero, mensagem):
        self.numero = numero
        self.mensagem = mensagem

    def enviar_mensagem(self):
        print(type(self).__name__ + "(" + str(self.numero) + ").", self.mensagem)

class NotificacaoPush(Mensagem):
    def __init__(self, dispositivo_id, mensagem):
        self.dispositivo_id = dispositivo_id
        self.mensagem = mensagem

    def enviar_mensagem(self):
        print("Notificação Push" + "(" + str(self.dispositivo_id) + ").", self.mensagem)

email = Email(destinatario="joao.silva@email.com", assunto="Reunião", corpo="Reunião marcada para as 10h.")
sms = SMS(numero="912345678", mensagem="A sua Encomenda Chegou!")
notificacao = NotificacaoPush(dispositivo_id="abc123", mensagem="Tem uma Nova Mensagem.")

def realizar_envio(nome):
    if isinstance(nome, Mensagem):
        nome.enviar_mensagem()

realizar_envio(email)
realizar_envio(sms)
realizar_envio(notificacao)