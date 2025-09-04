import unittest
import os
from PIL import Image
from src.qrcode_generator import generate_pix_qrcode, create_pix_payload, crc16

class TestQRCodePixGenerator(unittest.TestCase):
    def setUp(self):
        """Configura o ambiente antes de cada teste."""
        self.chave_pix = "teste@exemplo.com"
        self.valor = 100.00
        self.descricao = "Pagamento Teste"
        self.output_path = "test_qrcode.png"

    def tearDown(self):
        """Limpa o ambiente após cada teste."""
        if os.path.exists(self.output_path):
            os.remove(self.output_path)

    def test_generate_qrcode_valid_input(self):
        """Testa se o QR code é gerado e salvo corretamente com entradas válidas."""
        result = generate_pix_qrcode(self.chave_pix, self.valor, self.descricao, self.output_path)
        
        # Verifica se o caminho retornado é o esperado
        self.assertEqual(result, self.output_path)
        
        # Verifica se o arquivo foi criado
        self.assertTrue(os.path.exists(self.output_path))
        
        # Verifica se o arquivo é uma imagem válida
        with Image.open(self.output_path) as img:
            self.assertEqual(img.format, "PNG")

    def test_create_pix_payload(self):
        """Testa se o payload PIX é gerado corretamente."""
        payload = create_pix_payload(self.chave_pix, self.valor, self.descricao)
        expected = (
            f"00020126{len(self.chave_pix) + 14:02d}0014br.gov.bcb.pix01{len(self.chave_pix):02d}{self.chave_pix}"
            f"52040000530398654{len(f'{self.valor:.2f}'):02d}{self.valor:.2f}"
            f"5802BR59{len(self.descricao):02d}{self.descricao}6304"
        )
        self.assertEqual(payload, expected)

    def test_calculate_crc16(self):
        """Testa o cálculo do CRC16 para um payload conhecido."""
        # Payload de exemplo do manual do PIX (Banco Central)
        test_payload = "00020126580014BR.GOV.BCB.PIX0136123e4567-e12b-12d1-a456-426655440000530398654040.005802BR5913Fulano de Tal6008BRASILIA62070503***6304"
        expected_crc16 = "99FF"  # CRC16 conhecido para este payload
        result_crc16 = crc16(test_payload)
        self.assertEqual(result_crc16, expected_crc16)
    
    def test_generate_qrcode_invalid_valor(self):
        """Testa se a função lida corretamente com valor negativo."""
        with self.assertRaises(ValueError):
            generate_pix_qrcode(self.chave_pix, -10.00, self.descricao, self.output_path)

    def test_generate_qrcode_empty_chave(self):
        """Testa se a função lida corretamente com chave PIX vazia."""
        with self.assertRaises(ValueError):
            generate_pix_qrcode("", self.valor, self.descricao, self.output_path)

    def test_generate_qrcode_empty_descricao(self):
        """Testa se a função aceita descrição vazia."""
        result = generate_pix_qrcode(self.chave_pix, self.valor, "", self.output_path)
        self.assertEqual(result, self.output_path)
        self.assertTrue(os.path.exists(self.output_path))

if __name__ == "__main__":
    unittest.main()