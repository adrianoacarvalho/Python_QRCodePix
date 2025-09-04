# Python_QRCodePix
Ferramenta em Python para gerar QRCodes para pagamentos via PIX.


## Funcionalidades
- Gera QR codes dinâmicos para transações PIX.
- Suporta personalização de valores, chaves PIX e informações adicionais.
- Exporta QR codes como imagem (PNG/JPEG).

## Instalação
1. Clone o repositório:
   ```bash
   git clone https://github.com/adrianoacarvalho/Python_QRCodePix.git

2. Instale as dependências:
   ```bash
   pip install -r requirements.txt

3. Configure as chaves PIX e outros parâmetros no arquivo config.py.

## Exemplo de Uso
    from src.qrcode_generator import generate_pix_qrcode

    chave_pix = "sua-chave-pix@exemplo.com"
    valor = 100.00
    qrcode_path = generate_pix_qrcode(chave_pix, valor, "Pagamento Exemplo")
    print(f"QR Code gerado em: {qrcode_path}")

## Requisitos

Python 3.8+
Bibliotecas: qrcode, pillow

