import qrcode

def generate_pix_qrcode(chave_pix, valor, descricao, output_path="qrcode_pix.png"):
    """
    Gera um QR code para pagamento PIX.
    
    Args:
        chave_pix (str): Chave PIX (CPF, e-mail, telefone, etc.).
        valor (float): Valor do pagamento.
        descricao (str): Descrição do pagamento.
        output_path (str): Caminho para salvar o QR code.
    
    Returns:
        str: Caminho do arquivo gerado.
    """
    # Formato do payload PIX (simplificado)
    payload = (
        f"000201"  # Versão do payload
        f"26{len(chave_pix) + 14}0014br.gov.bcb.pix01{len(chave_pix)}{chave_pix}"  # Chave PIX
        f"52040000"  # Categoria
        f"5303986"  # Moeda (BRL)
        f"54{len(str(valor))}{valor:.2f}"  # Valor
        f"5802BR"  # País
        f"59{len(descricao)}{descricao}"  # Descrição
        f"6304"  # CRC16 (checksum, simplificado para exemplo)
    )
    
    # Gera o QR code
    qr = qrcode.QRCode(version=1, box_size=10, border=4)
    qr.add_data(payload)
    qr.make(fit=True)
    
    # Salva como imagem
    img = qr.make_image(fill="black", back_color="white")
    img.save(output_path)
    
    return output_path