# Precifica Artesanal

Aplicativo em português para calcular preços de venda e organizar produtos, serviços e vendas de um pequeno negócio artesanal. No Windows, o Precifica funciona em uma janela desktop própria; não é necessário abrir um navegador.

## Instalar a primeira versão no Windows

1. Abra a página de [Releases do Precifica](https://github.com/Patricker487/precifica-artesanal/releases).
2. Na versão mais recente, baixe o arquivo `Precifica.exe` e salve-o em uma pasta do computador. O aplicativo não precisa de instalação nem de Python.
3. Abra `Precifica.exe`. Na primeira execução, o Windows pode solicitar confirmação para abrir o arquivo; confirme somente se ele foi baixado da página oficial do repositório.
4. Se o aplicativo informar que falta o WebView2 Runtime, instale o [Microsoft Edge WebView2 Runtime](https://developer.microsoft.com/microsoft-edge/webview2/) e abra o Precifica novamente. Esse componente já vem na maioria dos computadores com Windows 10 e 11.
5. Na tela inicial do Precifica, escolha **Criar perfil**, informe um nickname e crie uma senha com pelo menos 8 caracteres. Use **Entrar** nas próximas vezes.

O executável é um aplicativo desktop; o WebView2 exibe a interface dentro da própria janela. O Precifica inicia um serviço local apenas enquanto está aberto, sem publicar seus dados na internet.

## Como usar

### Calcular um preço

Na calculadora, informe os custos de materiais e do lote, as horas de trabalho e o valor da sua hora. Defina também quantas unidades o lote produz, as taxas da venda e a margem desejada. O Precifica apresenta o custo por unidade, o preço sugerido, o lucro estimado e a margem real.

O cálculo considera:

- **Custo do lote** = materiais + outros custos + (horas de trabalho × valor da hora).
- **Custo por unidade** = custo do lote ÷ unidades produzidas.
- **Preço sugerido** = custo por unidade ÷ (1 − taxas − margem).

Taxas e margem são percentuais sobre o preço de venda; a soma delas precisa ser inferior a 100%. O resultado é uma estimativa: confira se todos os custos foram incluídos antes de definir o preço final.

### Organizar catálogo e vendas

- Em **Meu catálogo**, cadastre produtos e serviços com descrição, preço e custo. Os itens podem ser editados ou removidos.
- Em **Registrar venda**, escolha os itens do catálogo, informe as quantidades e registre a venda com uma observação opcional.
- Em **Meu histórico**, consulte as vendas registradas no perfil.

Os dados do catálogo e das vendas ficam associados ao perfil conectado. O histórico mantém os valores e nomes dos itens registrados na venda, mesmo se o item sair do catálogo depois.

## Dados e privacidade

- O Precifica usa um banco SQLite local e não sincroniza informações com a nuvem.
- No executável, o banco de dados e o log ficam em `%LOCALAPPDATA%\Precifica` (`precifica.db` e `precifica.log`).
- Na primeira execução, se houver um `precifica.db` ao lado do executável ou nas pastas próximas, o Precifica o copia para a pasta local. O arquivo original não é removido.
- Para fazer backup, feche o aplicativo e copie `%LOCALAPPDATA%\Precifica\precifica.db` para outro local seguro. Para atualizar o aplicativo, baixe e substitua o executável; não apague a pasta de dados.
- Perfis antigos sem senha definem uma senha no primeiro acesso. Faça isso apenas para o perfil correto.

## Executar ou gerar pelo código-fonte

Para executar em uma janela desktop, no Windows com Python instalado:

```powershell
python -m pip install -r requirements.txt
python desktop_app.py
```

Para usar a versão web durante o desenvolvimento, execute `python app.py` e acesse `http://127.0.0.1:5000`.

Para gerar `dist\Precifica.exe` e um atalho do Windows, execute `gerar_exe.bat`.

## Tecnologias

Python, Flask, SQLite, pywebview, HTML, CSS, JavaScript e PyInstaller.
