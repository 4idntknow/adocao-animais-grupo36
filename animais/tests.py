from rest_framework.test import APITestCase
from rest_framework import status

from .models import Animal



class AnimalAPITests(APITestCase):

    def setUp(self):
        self.animal = Animal.objects.create(
            nome="Rex",
            especie="cachorro",
            porte=Animal.Porte.MEDIO,
            idade_meses=24,
            castrado=True,
            status=Animal.Status.DISPONIVEL,
            descricao="Animal para testes."
        )

    def test_listar_animais(self):
        resposta = self.client.get('/api/animais/')

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )

        
        self.assertIn('count', resposta.data)
        self.assertIn('next', resposta.data)
        self.assertIn('previous', resposta.data)
        self.assertIn('results', resposta.data)

        
        self.assertEqual(resposta.data['count'], 1)

        self.assertEqual(
            len(resposta.data['results']),
            1
        )

        
        self.assertEqual(
            resposta.data['results'][0]['nome'],
            'Rex'
        )

    def test_paginacao_animais(self):
        for i in range(6):
            Animal.objects.create(
                nome=f"Animal {i + 1}",
                especie="cachorro",
                porte=Animal.Porte.PEQUENO,
                idade_meses=12,
                castrado=True,
                status=Animal.Status.DISPONIVEL,
                descricao="Animal para teste de paginacao."
            )

        resposta = self.client.get('/api/animais/')

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(resposta.data['count'], 7)
        self.assertEqual(len(resposta.data['results']), 5)
        self.assertIsNotNone(resposta.data['next'])
        self.assertIsNone(resposta.data['previous'])

        segunda_pagina = self.client.get('/api/animais/?page=2')

        self.assertEqual(
            segunda_pagina.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(len(segunda_pagina.data['results']), 2)
        self.assertIsNone(segunda_pagina.data['next'])
        self.assertIsNotNone(segunda_pagina.data['previous'])

    def test_criar_animal(self):
        dados = {
            "nome": "Luna",
            "especie": "gato",
            "porte": "pequeno",
            "idade_meses": 12,
            "castrado": True,
            "status": "disponivel",
            "descricao": "Gatinha para teste."
        }

        resposta = self.client.post(
            '/api/animais/',
            dados,
            format='json'
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_201_CREATED
        )

        self.assertEqual(resposta.data['nome'], 'Luna')

        self.assertEqual(Animal.objects.count(), 2)

    def test_nome_invalido(self):
        dados = {
            "nome": "R",
            "especie": "cachorro",
            "porte": "medio",
            "idade_meses": 24,
            "castrado": True,
            "status": "disponivel",
            "descricao": "Teste de nome invalido."
        }

        resposta = self.client.post(
            '/api/animais/',
            dados,
            format='json'
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_400_BAD_REQUEST
        )

        self.assertIn('nome', resposta.data)

    def test_idade_negativa(self):
        dados = {
            "nome": "Luna",
            "especie": "gato",
            "porte": "pequeno",
            "idade_meses": -5,
            "castrado": True,
            "status": "disponivel",
            "descricao": "Teste de idade negativa."
        }

        resposta = self.client.post(
            '/api/animais/',
            dados,
            format='json'
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_400_BAD_REQUEST
        )

        self.assertIn('idade_meses', resposta.data)

    def test_detalhar_animal(self):
        resposta = self.client.get(
            f'/api/animais/{self.animal.id}/'
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(
            resposta.data['nome'],
            'Rex'
        )

    def test_animal_inexistente(self):
        resposta = self.client.get(
            '/api/animais/9999/'
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_404_NOT_FOUND
        )

    def test_atualizar_animal_put(self):
        dados = {
            "nome": "Rex Atualizado",
            "especie": "cachorro",
            "porte": "grande",
            "idade_meses": 30,
            "castrado": True,
            "status": "disponivel",
            "descricao": "Animal atualizado pelo PUT."
        }

        resposta = self.client.put(
            f'/api/animais/{self.animal.id}/',
            dados,
            format='json'
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(
            resposta.data['nome'],
            'Rex Atualizado'
        )

    def test_put_sem_campo_obrigatorio(self):
        dados = {
            "especie": "cachorro",
            "porte": "grande",
            "idade_meses": 30,
            "castrado": True,
            "status": "disponivel",
            "descricao": "Teste de PUT incompleto."
        }

        resposta = self.client.put(
            f'/api/animais/{self.animal.id}/',
            dados,
            format='json'
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_400_BAD_REQUEST
        )

        self.assertIn('nome', resposta.data)

    def test_atualizar_animal_patch(self):
        dados = {
            "descricao": "Descricao atualizada pelo PATCH."
        }

        resposta = self.client.patch(
            f'/api/animais/{self.animal.id}/',
            dados,
            format='json'
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(
            resposta.data['descricao'],
            'Descricao atualizada pelo PATCH.'
        )

        self.assertEqual(
            resposta.data['nome'],
            'Rex'
        )

    def test_remover_animal(self):
        animal_id = self.animal.id

        resposta = self.client.delete(
            f'/api/animais/{animal_id}/'
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_204_NO_CONTENT
        )

        self.assertFalse(
            Animal.objects.filter(id=animal_id).exists()
        )

    def test_verbo_nao_permitido(self):
        resposta = self.client.delete('/api/animais/')

        self.assertEqual(
            resposta.status_code,
            status.HTTP_405_METHOD_NOT_ALLOWED
        )

    def test_adotar_animal_disponivel(self):
        resposta = self.client.post(
            f'/api/animais/{self.animal.id}/adotar/'
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )

        self.animal.refresh_from_db()

        self.assertEqual(
            self.animal.status,
            'adotado'
        )

    def test_adotar_animal_em_processo(self):
        self.animal.status = 'em_processo'
        self.animal.save()

        resposta = self.client.post(
            f'/api/animais/{self.animal.id}/adotar/'
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )

        self.animal.refresh_from_db()

        self.assertEqual(
            self.animal.status,
            'adotado'
        )

    def test_adotar_animal_ja_adotado(self):
        self.animal.status = 'adotado'
        self.animal.save()

        resposta = self.client.post(
            f'/api/animais/{self.animal.id}/adotar/'
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_409_CONFLICT
        )

        self.assertEqual(
            resposta.data['erro'],
            'Animal não pode ser adotado.'
        )

    def test_filtrar_por_especie(self):
        resposta = self.client.get(
            '/api/animais/',
            {'especie': 'cachorro'}
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(resposta.data['count'], 1)

        self.assertEqual(
            len(resposta.data['results']),
            1
        )

        self.assertEqual(
            resposta.data['results'][0]['especie'],
            'cachorro'
        )

    def test_filtrar_por_porte(self):
        resposta = self.client.get(
            '/api/animais/',
            {'porte': 'medio'}
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(resposta.data['count'], 1)

        self.assertEqual(
            len(resposta.data['results']),
            1
        )

        self.assertEqual(
            resposta.data['results'][0]['porte'],
            'medio'
        )

    def test_filtrar_por_status(self):
        resposta = self.client.get(
            '/api/animais/',
            {'status': 'disponivel'}
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(resposta.data['count'], 1)

        self.assertEqual(
            len(resposta.data['results']),
            1
        )

        self.assertEqual(
            resposta.data['results'][0]['status'],
            'disponivel'
        )

    def test_resumo_animais(self):
        resposta = self.client.get(
            '/api/animais/resumo/'
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(
            resposta.data['total'],
            1
        )

        self.assertIn('por_status', resposta.data)
        self.assertIn('por_especie', resposta.data)
        self.assertIn('por_porte', resposta.data)

        self.assertEqual(
            len(resposta.data['por_status']),
            1
        )

        self.assertEqual(
            len(resposta.data['por_especie']),
            1
        )

        self.assertEqual(
            len(resposta.data['por_porte']),
            1
        )

    def test_buscar_animais(self):
        Animal.objects.create(
            nome="Luna",
            especie="gato",
            porte=Animal.Porte.PEQUENO,
            idade_meses=12,
            castrado=True,
            status=Animal.Status.DISPONIVEL,
            descricao="Gatinha para teste."
        )

        resposta = self.client.get(
            '/api/animais/',
            {'search': 'Rex'}
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(resposta.data['count'], 1)

        self.assertEqual(
            resposta.data['results'][0]['nome'],
            'Rex'
        )

    def test_ordenar_animais(self):
        Animal.objects.create(
            nome="Luna",
            especie="gato",
            porte=Animal.Porte.PEQUENO,
            idade_meses=12,
            castrado=True,
            status=Animal.Status.DISPONIVEL,
            descricao="Gatinha para teste."
        )

        resposta = self.client.get(
            '/api/animais/',
            {'ordering': 'nome'}
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(resposta.data['count'], 2)

        self.assertEqual(
            resposta.data['results'][0]['nome'],
            'Luna'
        )

        self.assertEqual(
            resposta.data['results'][1]['nome'],
            'Rex'
        )



