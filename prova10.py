import flet as ft # type: ignore

def main(page: ft.Page):
    page.title = "Formulário de Contato"

    def enviar_formulario(e):
        nome_val = nome.value.strip()
        email_val = email.value.strip()
        mensagem_val = mensagem.value.strip()
        if nome_val and email_val and mensagem_val:
            confirmacao.value = f"Formulário enviado com sucesso \nNome: {nome_val}\nEmail: {email_val}\nMensagem: {mensagem_val}"
            confirmacao.update()
            nome.value = ""
            email.value = ""
            mensagem.value = ""
            page.update()
        else:
            confirmacao.value = "Por favor, preencher todos os campos"
            confirmacao.update()

    nome = ft.TextField(label="Nome", width=200)
    email = ft.TextField(label="Email", width=200)
    mensagem = ft.TextField(label="Mensagem", width=200, multiline=True, height=100)
    botao_enviar = ft.ElevatedButton("Enviar", on_click=enviar_formulario)
    confirmacao = ft.Text("")

    page.add(
        nome,
        email,
        mensagem,
        botao_enviar,
        confirmacao
    )

ft.app(target=main)