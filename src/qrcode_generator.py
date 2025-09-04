import qrcode
from typing import Union

def crc16(payload: str) -> str:
    polynomial = 0x1021
    crc = 0xFFFF

    # Calcula o CRC16-CCITT
    for byte in payload.encode("utf-8"):
        crc ^= (byte << 8)
        for _ in range(8):
            if crc & 0x8000:
                crc = ((crc << 1) ^ polynomial) 
            else:
                crc = (crc << 1) 
            crc &= 0xFFFF

    return format(crc, "04X")


def create_pix_payload(chave_pix, valor, descricao):
    """
    Cria o payload PIX sem o CRC16.
    
    Args:
        chave_pix (str): Chave PIX (CPF, e-mail, telefone, etc.).
        valor (float): Valor do pagamento.
        descricao (str): Descrição do pagamento.
    
    Returns:
        str: Payload PIX sem o CRC16.
    """
    if not chave_pix:
        raise ValueError("A chave PIX não pode ser vazia")
    if valor < 0:
        raise ValueError("O valor não pode ser negativo")
    
    # Formato do payload PIX (sem o CRC16)
    payload = (
        f"000201"  # Versão
        f"26{len(chave_pix) + 14:02d}0014br.gov.bcb.pix01{len(chave_pix):02d}{chave_pix}"  # Chave PIX
        f"52040000"  # Categoria
        f"5303986"  # Moeda (BRL)
        f"54{len(f'{valor:.2f}'):02d}{valor:.2f}"  # Valor
        f"5802BR"  # País
        f"59{len(descricao):02d}{descricao}"  # Descrição
        f"6304"  # Campo para o CRC16 (placeholder)
    )
    return payload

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
    
    # Gera o payload sem o CRC16
    payload = create_pix_payload(chave_pix, valor, descricao)
    
    # Calcula o CRC16 e adiciona ao payload
    result_Crc16 = crc16(payload)
    full_payload = payload[:-4] + f"6304{result_Crc16}"  # Substitui o placeholder pelo CRC16
    
    # Gera o QR code
    qr = qrcode.QRCode(version=1, box_size=10, border=4)
    qr.add_data(full_payload)
    qr.make(fit=True)
    
    # Salva como imagem
    img = qr.make_image(fill="black", back_color="white")
    img.save(output_path)
    
    return output_path