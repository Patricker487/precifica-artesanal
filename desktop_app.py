import ctypes
import logging
import os
import secrets
import sys
import threading
from pathlib import Path

import webview
from werkzeug.serving import make_server


PASTA_PROJETO = Path(__file__).resolve().parent
PASTA_RECURSOS = Path(getattr(sys, "_MEIPASS", PASTA_PROJETO))


def configurar_logs():
    if getattr(sys, "frozen", False):
        pasta_dados = Path(
            os.environ.get("LOCALAPPDATA", Path.home() / "AppData" / "Local")
        ) / "Precifica"
    else:
        pasta_dados = PASTA_PROJETO

    pasta_dados.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
        handlers=[
            logging.FileHandler(pasta_dados / "precifica.log", encoding="utf-8"),
            *([] if getattr(sys, "frozen", False) else [logging.StreamHandler()]),
        ],
    )


def main():
    configurar_logs()
    os.environ.setdefault("PRECIFICA_SECRET_KEY", secrets.token_urlsafe(32))

    from app import app

    arquivo_html = PASTA_RECURSOS / "index.html"
    if not arquivo_html.is_file():
        raise FileNotFoundError(f"Arquivo da interface não encontrado: {arquivo_html}")

    servidor = make_server("127.0.0.1", 0, app, threaded=True)
    thread_servidor = threading.Thread(
        target=servidor.serve_forever,
        name="precifica-local",
        daemon=True,
    )

    try:
        thread_servidor.start()
        endereco = f"http://127.0.0.1:{servidor.server_port}/"
        logging.info("Iniciando o Precifica em janela desktop.")
        webview.create_window(
            "Precifica — Precificação Artesanal",
            endereco,
            width=1280,
            height=850,
            min_size=(900, 600),
            background_color="#f8f5ee",
        )
        webview.start(debug=False)
    finally:
        servidor.shutdown()
        thread_servidor.join(timeout=3)
        servidor.server_close()


def mostrar_erro():
    mensagem = (
        "O Precifica não conseguiu iniciar. "
        "Consulte o arquivo precifica.log na pasta de dados do aplicativo."
    )
    if os.name == "nt":
        ctypes.windll.user32.MessageBoxW(0, mensagem, "Precifica", 0x10)
    else:
        print(mensagem, file=sys.stderr)


if __name__ == "__main__":
    try:
        main()
    except Exception:
        logging.exception("Não foi possível iniciar o Precifica.")
        mostrar_erro()
        raise SystemExit(1)
