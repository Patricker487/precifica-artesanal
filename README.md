# 🧁 Precifica Artesanal

**Uma ferramenta para ajudar artesãos e pequenos produtores a calcular preços, organizar produtos e registrar vendas.**

O Precifica reúne a calculadora de preços, o catálogo e o histórico de vendas em um aplicativo local. No Windows, pode ser aberto em uma janela desktop própria, sem iniciar um navegador manualmente.

> Projeto de portfólio em desenvolvimento, criado para fins de aprendizado e demonstração.

## ✨ Funcionalidades

- 🧮 **Calculadora de preços:** materiais, custos extras, mão de obra, quantidade, taxas e margem.
- 📦 **Catálogo:** cadastro, edição e remoção de produtos e serviços, com preço e custo.
- 💰 **Registro de vendas:** registre vários itens e quantidades em uma venda.
- 📜 **Histórico:** consulte as vendas associadas ao perfil conectado.
- 👤 **Perfis:** crie um perfil com nickname e senha; os dados são separados por conta.
- 🗄️ **Armazenamento local:** os dados ficam em SQLite no computador, sem sincronização na nuvem.

## Instalar a primeira versão no Windows

1. Abra a página de [Releases do Precifica](https://github.com/Patricker487/precifica-artesanal/releases).
2. Na versão mais recente, baixe `Precifica.exe` e salve-o em uma pasta do computador. Não é necessário instalar Python nem executar um instalador.
3. Abra `Precifica.exe`. Se o aplicativo informar que falta o WebView2 Runtime, instale o [Microsoft Edge WebView2 Runtime](https://developer.microsoft.com/microsoft-edge/webview2/) e tente novamente. Ele já está disponível na maioria das instalações atuais do Windows 10 e 11.
4. Na tela de acesso, escolha **Criar perfil**, informe um nickname e uma senha com pelo menos 8 caracteres. Nas próximas vezes, use **Entrar**.

O WebView2 mostra a interface dentro da janela do Precifica. O aplicativo inicia um serviço local somente enquanto está aberto; não publica seus dados na internet.

## Como funciona

### Calcular um preço

Informe materiais e outros custos do lote, horas de trabalho, valor da hora, unidades produzidas, taxas e margem desejada. O Precifica apresenta o custo por unidade, preço sugerido, lucro estimado e margem real.

- **Custo do lote** = materiais + outros custos + (horas × valor da hora).
- **Custo por unidade** = custo do lote ÷ unidades produzidas.
- **Preço sugerido** = custo por unidade ÷ (1 − taxas − margem).

Taxas e margem são percentuais sobre o preço de venda; sua soma deve ser inferior a 100%. O resultado é uma estimativa, então confira se todos os custos foram incluídos antes de definir o preço final.

### Catálogo e vendas

Em **Meu catálogo**, cadastre produtos ou serviços com descrição, tipo, preço e custo. Em **Registrar venda**, escolha os itens e quantidades e salve a venda, com uma observação opcional. **Meu histórico** mostra as vendas do perfil conectado. O registro da venda preserva os nomes e valores usados, mesmo que o item seja removido do catálogo depois.

## Executar pelo código-fonte

Clone o repositório ou baixe o ZIP e abra a pasta do projeto no terminal. No Windows, você pode criar e ativar um ambiente virtual:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Para abrir a janela desktop, execute:

```powershell
python desktop_app.py
```

Isso requer o WebView2 Runtime. Para executar a versão web de desenvolvimento, use `python app.py` e acesse `http://127.0.0.1:5000` no navegador.

Para gerar o executável e um atalho do Windows, execute `gerar_exe.bat`.

## Dados, privacidade e segurança

- Ao executar pelo código-fonte, o banco `precifica.db` fica na pasta do projeto. No executável, o banco e o log ficam em `%LOCALAPPDATA%\Precifica`.
- Na primeira execução do executável, um banco existente ao lado dele ou nas pastas próximas é copiado para a pasta local; o original não é removido.
- Para fazer backup no Windows, feche o aplicativo e copie `%LOCALAPPDATA%\Precifica\precifica.db` para outro local seguro. Ao atualizar o executável, não apague essa pasta.
- O arquivo de banco não é distribuído no repositório, para evitar publicar dados pessoais.
- As senhas são armazenadas como hashes. Perfis antigos sem senha definem uma senha no primeiro acesso; faça isso apenas para o perfil correto.

Este é um projeto de portfólio e não deve ser considerado pronto para uso comercial em produção. Revise a configuração de segurança antes de disponibilizá-lo publicamente.

## Tecnologias

HTML, CSS, JavaScript, Python, Flask, SQLite, pywebview e PyInstaller.

## Autor

Desenvolvido por [Patricker487](https://github.com/Patricker487).
