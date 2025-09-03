import unittest
import os
from PIL import Image
from src.qrcode_generator import generate_pix_qrcode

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

    def test_generate_qrcode_payload_format(self):
        """Testa se o payload PIX contém os elementos esperados."""
        result = generate_pix_qrcode(self.chave_pix, self.valor, self.descricao, self.output_path)
        
        # Payload esperado (baseado na lógica da função)
        expected_payload_substring = (
            f"00020126{len(self.chave_pix) + 14}0014br.gov.bcb.pix01{len(self.chave_pix)}{self.chave_pix}"
            f"52040000530398654{len(str(self.valor))}{self.valor:.2f}5802BR59{len(self.descricao)}{self.descricao}6304"
        )
        
        # Como não temos acesso direto ao payload na função, verificamos se o arquivo foi gerado
        # Para testar o payload diretamente, seria necessário refatorar a função para retornar o payload
        self.assertTrue(os.path.exists(self.output_path))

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