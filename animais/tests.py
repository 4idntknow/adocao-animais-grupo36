from rest_framework.test import APITestCase
from rest_framework import status

from .models import Animal, Abrigo, Adotante, Adocao



class AnimalAPITests(APITestCase):

    def setUp(self):
        self.abrigo = Abrigo.objects.create(
        nome="Abrigo Esperança",
        endereco="Rua das Flores, 100",
        telefone="98999999999",
        capacidade=50
    )

        self.animal = Animal.objects.create(
        nome="Rex",
        especie="cachorro",
        porte=Animal.Porte.MEDIO,
        idade_meses=24,
        castrado=True,
        status=Animal.Status.DISPONIVEL,
        descricao="Animal para testes.",
        abrigo=self.abrigo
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
                descricao="Animal para teste de paginacao.",
                abrigo=self.abrigo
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
            "descricao": "Gatinha para teste.",
            "abrigo": self.abrigo.id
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

        self.assertEqual(
        resposta.data['abrigo'],
        self.abrigo.id
        )

        self.assertEqual(Animal.objects.count(), 2)

    def test_nome_invalido(self):
        dados = {
            "nome": "R",
            "especie": "cachorro",
            "porte": "medio",
            "idade_meses": 24,
            "castrado": True,
            "status": "disponivel",
            "descricao": "Teste de nome invalido.",
            "abrigo": self.abrigo.id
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
            "descricao": "Teste de idade negativa.",
            "abrigo": self.abrigo.id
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
            "descricao": "Animal atualizado pelo PUT.",
            "abrigo": self.abrigo.id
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
            "descricao": "Teste de PUT incompleto.",
            "abrigo": self.abrigo.id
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
            descricao="Gatinha para teste.",
            abrigo=self.abrigo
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
            descricao="Gatinha para teste.",
            abrigo=self.abrigo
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

    def test_criar_animal_com_abrigo(self):
        dados = {
            "nome": "Thor",
            "especie": "cachorro",
            "porte": "grande",
            "idade_meses": 36,
            "castrado": True,
            "status": "disponivel",
            "descricao": "Animal associado ao abrigo.",
            "abrigo": self.abrigo.id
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

        self.assertEqual(
            resposta.data['abrigo'],
            self.abrigo.id
        )

        animal = Animal.objects.get(
            id=resposta.data['id']
        )

        self.assertEqual(
            animal.abrigo_id,
            self.abrigo.id
        )

    def test_criar_animal_com_abrigo_inexistente(self):
        dados = {
            "nome": "Thor",
            "especie": "cachorro",
            "porte": "grande",
            "idade_meses": 36,
            "castrado": True,
            "status": "disponivel",
            "descricao": "Teste de abrigo inexistente.",
            "abrigo": 999999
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

        self.assertIn('abrigo', resposta.data)

        self.assertTrue(resposta.data['abrigo'])

        self.assertEqual(Animal.objects.count(), 1)

    def test_filtrar_animais_por_abrigo(self):
        outro_abrigo = Abrigo.objects.create(
            nome="Abrigo Vida Nova",
            endereco="Rua Central, 200",
            telefone="98988888888",
            capacidade=80
        )

        Animal.objects.create(
            nome="Luna",
            especie="gato",
            porte=Animal.Porte.PEQUENO,
            idade_meses=12,
            castrado=True,
            status=Animal.Status.DISPONIVEL,
            descricao="Animal de outro abrigo.",
            abrigo=outro_abrigo
        )

        resposta = self.client.get(
            '/api/animais/',
            {'abrigo': self.abrigo.id}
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
            resposta.data['results'][0]['nome'],
            'Rex'
        )

        self.assertEqual(
            resposta.data['results'][0]['abrigo'],
            self.abrigo.id
        )

    def test_remover_abrigo_em_uso(self):
        abrigo_id = self.abrigo.id

        resposta = self.client.delete(
            f'/api/abrigos/{abrigo_id}/'
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_409_CONFLICT
        )

        self.assertIn('erro', resposta.data)

        self.assertTrue(resposta.data['erro'])

        self.assertTrue(
            Abrigo.objects.filter(id=abrigo_id).exists()
        )

        self.assertTrue(
            Animal.objects.filter(id=self.animal.id).exists()
        )





class AbrigoAPITests(APITestCase):

    def setUp(self):
        self.abrigo = Abrigo.objects.create(
            nome="Abrigo Esperança",
            endereco="Rua das Flores, 100",
            telefone="98999999999",
            capacidade=50
        ) 

    def test_listar_abrigos(self):
        resposta = self.client.get('/api/abrigos/')

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(resposta.data['count'], 1)

        self.assertEqual(
            resposta.data['results'][0]['nome'],
            'Abrigo Esperança'
        )      

    def test_detalhar_abrigo(self):
        resposta = self.client.get(
            f'/api/abrigos/{self.abrigo.id}/'
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(
            resposta.data['nome'],
            'Abrigo Esperança'
        )

    def test_detalhar_abrigo(self):
        resposta = self.client.get(
            f'/api/abrigos/{self.abrigo.id}/'
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(
            resposta.data['nome'],
            'Abrigo Esperança'
        )

    def test_criar_abrigo(self):
        dados = {
            "nome": "Abrigo Vida Nova",
            "endereco": "Rua Central, 200",
            "telefone": "98988888888",
            "capacidade": 80
        }

        resposta = self.client.post(
            '/api/abrigos/',
            dados,
            format='json'
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_201_CREATED
        )

        self.assertEqual(
            resposta.data['nome'],
            'Abrigo Vida Nova'
        )

        self.assertEqual(Abrigo.objects.count(), 2)

    def test_atualizar_abrigo_put(self):
        dados = {
            "nome": "Abrigo Atualizado",
            "endereco": "Rua Nova, 300",
            "telefone": "98977777777",
            "capacidade": 100
        }

        resposta = self.client.put(
            f'/api/abrigos/{self.abrigo.id}/',
            dados,
            format='json'
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )

        self.abrigo.refresh_from_db()

        self.assertEqual(
            self.abrigo.nome,
            'Abrigo Atualizado'
        )

        self.assertEqual(self.abrigo.capacidade, 100)

    def test_atualizar_abrigo_patch(self):
        dados = {
            "capacidade": 75
        }

        resposta = self.client.patch(
            f'/api/abrigos/{self.abrigo.id}/',
            dados,
            format='json'
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )

        self.abrigo.refresh_from_db()

        self.assertEqual(self.abrigo.capacidade, 75)

        self.assertEqual(
            self.abrigo.nome,
            'Abrigo Esperança'
        )

    def test_remover_abrigo(self):
        abrigo_id = self.abrigo.id

        resposta = self.client.delete(
            f'/api/abrigos/{abrigo_id}/'
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_204_NO_CONTENT
        )

        self.assertFalse(
            Abrigo.objects.filter(id=abrigo_id).exists()
        )

class AdotanteAPITests(APITestCase):

    def setUp(self):
        self.adotante = Adotante.objects.create(
            nome="Maria Silva",
            cpf="12345678901",
            telefone="98999999999",
            possui_outros_animais=False
        )

    def test_listar_adotantes(self):
        resposta = self.client.get('/api/adotantes/')

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(resposta.data['count'], 1)

        self.assertEqual(
            resposta.data['results'][0]['nome'],
            'Maria Silva'
        )

    def test_detalhar_adotante(self):
        resposta = self.client.get(
            f'/api/adotantes/{self.adotante.id}/'
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(
            resposta.data['nome'],
            'Maria Silva'
        )

        self.assertEqual(
            resposta.data['cpf'],
            '12345678901'
        )

    def test_criar_adotante(self):
        dados = {
            "nome": "Joao Santos",
            "cpf": "98765432100",
            "telefone": "98988888888",
            "possui_outros_animais": True
        }

        resposta = self.client.post(
            '/api/adotantes/',
            dados,
            format='json'
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_201_CREATED
        )

        self.assertEqual(
            resposta.data['nome'],
            'Joao Santos'
        )

        self.assertEqual(Adotante.objects.count(), 2)

    def test_atualizar_adotante_put(self):
        dados = {
            "nome": "Maria Atualizada",
            "cpf": "12345678901",
            "telefone": "98977777777",
            "possui_outros_animais": True
        }

        resposta = self.client.put(
            f'/api/adotantes/{self.adotante.id}/',
            dados,
            format='json'
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )

        self.adotante.refresh_from_db()

        self.assertEqual(
            self.adotante.nome,
            'Maria Atualizada'
        )

        self.assertEqual(
            self.adotante.telefone,
            '98977777777'
        )

        self.assertTrue(
            self.adotante.possui_outros_animais
        )

    def test_atualizar_adotante_patch(self):
        dados = {
            "possui_outros_animais": True
        }

        resposta = self.client.patch(
            f'/api/adotantes/{self.adotante.id}/',
            dados,
            format='json'
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )

        self.adotante.refresh_from_db()

        self.assertTrue(
            self.adotante.possui_outros_animais
        )

        self.assertEqual(
            self.adotante.nome,
            'Maria Silva'
        )

    def test_remover_adotante(self):
        adotante_id = self.adotante.id

        resposta = self.client.delete(
            f'/api/adotantes/{adotante_id}/'
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_204_NO_CONTENT
        )

        self.assertFalse(
            Adotante.objects.filter(
                id=adotante_id
            ).exists()
        )

    def test_criar_adotante_cpf_invalido(self):
        dados = {
            "nome": "Joao Santos",
            "cpf": "12345",
            "telefone": "98988888888",
            "possui_outros_animais": False
        }

        resposta = self.client.post(
            '/api/adotantes/',
            dados,
            format='json'
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_400_BAD_REQUEST
        )

        self.assertIn('cpf', resposta.data)

        self.assertEqual(Adotante.objects.count(), 1)

    def test_criar_adotante_cpf_duplicado(self):
        dados = {
            "nome": "Joao Santos",
            "cpf": self.adotante.cpf,
            "telefone": "98988888888",
            "possui_outros_animais": False
        }

        resposta = self.client.post(
            '/api/adotantes/',
            dados,
            format='json'
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_400_BAD_REQUEST
        )

        self.assertIn('cpf', resposta.data)

        self.assertEqual(Adotante.objects.count(), 1)

class AdocaoAPITests(APITestCase):

    def setUp(self):
        self.abrigo = Abrigo.objects.create(
            nome="Abrigo Esperança",
            endereco="Rua das Flores, 100",
            telefone="98999999999",
            capacidade=50
        )

        self.animal = Animal.objects.create(
            nome="Rex",
            especie="cachorro",
            porte=Animal.Porte.MEDIO,
            idade_meses=24,
            castrado=True,
            status=Animal.Status.DISPONIVEL,
            descricao="Animal para testes.",
            abrigo=self.abrigo
        )

        self.adotante = Adotante.objects.create(
            nome="Maria Silva",
            cpf="12345678901",
            telefone="98999999999",
            possui_outros_animais=False
        )

        self.adocao = Adocao.objects.create(
            animal=self.animal,
            adotante=self.adotante,
            status="em_analise",
            termo_assinado=False,
            observacoes="Adocao para testes."
        )

    def test_listar_adocoes(self):
        resposta = self.client.get('/api/adocoes/')

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(resposta.data['count'], 1)

        self.assertEqual(
            resposta.data['results'][0]['status'],
            'em_analise'
        )

    def test_detalhar_adocao(self):
        resposta = self.client.get(
            f'/api/adocoes/{self.adocao.id}/'
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(
            resposta.data['animal'],
            self.animal.id
        )

        self.assertEqual(
            resposta.data['adotante'],
            self.adotante.id
        )

        self.assertEqual(
            resposta.data['status'],
            'em_analise'
        )

    def test_criar_adocao(self):
        outro_animal = Animal.objects.create(
            nome="Luna",
            especie="gato",
            porte=Animal.Porte.PEQUENO,
            idade_meses=12,
            castrado=True,
            status=Animal.Status.DISPONIVEL,
            descricao="Animal para nova adocao.",
            abrigo=self.abrigo
        )

        dados = {
            "animal": outro_animal.id,
            "adotante": self.adotante.id,
            "status": "em_analise",
            "termo_assinado": False,
            "observacoes": "Nova adocao."
        }

        resposta = self.client.post(
            '/api/adocoes/',
            dados,
            format='json'
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_201_CREATED
        )

        self.assertEqual(
            resposta.data['animal'],
            outro_animal.id
        )

        self.assertEqual(
            resposta.data['adotante'],
            self.adotante.id
        )

        self.assertEqual(Adocao.objects.count(), 2)

    def test_atualizar_adocao_put(self):
        dados = {
            "animal": self.animal.id,
            "adotante": self.adotante.id,
            "status": "em_analise",
            "termo_assinado": True,
            "observacoes": "Adocao atualizada pelo PUT."
        }

        resposta = self.client.put(
            f'/api/adocoes/{self.adocao.id}/',
            dados,
            format='json'
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )

        self.adocao.refresh_from_db()

        self.assertTrue(
            self.adocao.termo_assinado
        )

        self.assertEqual(
            self.adocao.observacoes,
            'Adocao atualizada pelo PUT.'
        )

    def test_atualizar_adocao_patch(self):
        dados = {
            "observacoes": "Observacao atualizada pelo PATCH."
        }

        resposta = self.client.patch(
            f'/api/adocoes/{self.adocao.id}/',
            dados,
            format='json'
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK
        )

        self.adocao.refresh_from_db()

        self.assertEqual(
            self.adocao.observacoes,
            'Observacao atualizada pelo PATCH.'
        )

        self.assertEqual(
            self.adocao.status,
            'em_analise'
        )

        self.assertEqual(
            self.adocao.animal_id,
            self.animal.id
        )

        self.assertEqual(
            self.adocao.adotante_id,
            self.adotante.id
        )

    def test_remover_adocao(self):
        adocao_id = self.adocao.id

        resposta = self.client.delete(
            f'/api/adocoes/{adocao_id}/'
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_204_NO_CONTENT
        )

        self.assertFalse(
            Adocao.objects.filter(id=adocao_id).exists()
        )

        self.assertTrue(
            Animal.objects.filter(id=self.animal.id).exists()
        )

        self.assertTrue(
            Adotante.objects.filter(id=self.adotante.id).exists()
        )

    def test_remover_adotante_em_uso(self):
        adotante_id = self.adotante.id

        resposta = self.client.delete(
            f'/api/adotantes/{adotante_id}/'
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_409_CONFLICT
        )

        self.assertIn('erro', resposta.data)

        self.assertTrue(resposta.data['erro'])

        self.assertTrue(
            Adotante.objects.filter(id=adotante_id).exists()
        )

        self.assertTrue(
            Adocao.objects.filter(id=self.adocao.id).exists()
        )

    def test_remover_animal_em_uso(self):
        animal_id = self.animal.id

        resposta = self.client.delete(
            f'/api/animais/{animal_id}/'
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_409_CONFLICT
        )

        self.assertIn('erro', resposta.data)

        self.assertTrue(resposta.data['erro'])

        self.assertTrue(
            Animal.objects.filter(id=animal_id).exists()
        )

        self.assertTrue(
            Adocao.objects.filter(id=self.adocao.id).exists()
        )

    def test_criar_adocao_animal_inexistente(self):
        dados = {
            "animal": 999999,
            "adotante": self.adotante.id,
            "status": "em_analise",
            "termo_assinado": False,
            "observacoes": "Teste de animal inexistente."
        }

        resposta = self.client.post(
            '/api/adocoes/',
            dados,
            format='json'
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_400_BAD_REQUEST
        )

        self.assertIn('animal', resposta.data)

        self.assertEqual(Adocao.objects.count(), 1)

    def test_criar_adocao_adotante_inexistente(self):
        dados = {
            "animal": self.animal.id,
            "adotante": 999999,
            "status": "em_analise",
            "termo_assinado": False,
            "observacoes": "Teste de adotante inexistente."
        }

        resposta = self.client.post(
            '/api/adocoes/',
            dados,
            format='json'
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_400_BAD_REQUEST
        )

        self.assertIn('adotante', resposta.data)

        self.assertEqual(Adocao.objects.count(), 1)

    def test_criar_adocao_animal_ja_adotado(self):
        self.animal.status = Animal.Status.ADOTADO
        self.animal.save()

        dados = {
            "animal": self.animal.id,
            "adotante": self.adotante.id,
            "status": "em_analise",
            "termo_assinado": False,
            "observacoes": "Tentativa de nova adocao."
        }

        resposta = self.client.post(
            '/api/adocoes/',
            dados,
            format='json'
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_400_BAD_REQUEST
        )

        self.assertTrue(resposta.data)

        self.assertEqual(Adocao.objects.count(), 1)

    def test_criar_adocao_aprovada(self):
        outro_animal = Animal.objects.create(
            nome="Thor",
            especie="cachorro",
            porte=Animal.Porte.GRANDE,
            idade_meses=36,
            castrado=True,
            status=Animal.Status.DISPONIVEL,
            descricao="Animal para adocao aprovada.",
            abrigo=self.abrigo
        )

        dados = {
            "animal": outro_animal.id,
            "adotante": self.adotante.id,
            "status": "aprovada",
            "termo_assinado": True,
            "observacoes": "Adocao aprovada."
        }

        resposta = self.client.post(
            '/api/adocoes/',
            dados,
            format='json'
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_201_CREATED
        )

        self.assertEqual(
            resposta.data['status'],
            'aprovada'
        )

        outro_animal.refresh_from_db()

        self.assertEqual(
            outro_animal.status,
            Animal.Status.ADOTADO
        )

        self.assertEqual(Adocao.objects.count(), 2)

    def test_criar_adocao_concluida(self):
        outro_animal = Animal.objects.create(
            nome="Luna",
            especie="gato",
            porte=Animal.Porte.PEQUENO,
            idade_meses=12,
            castrado=True,
            status=Animal.Status.DISPONIVEL,
            descricao="Animal para adocao concluida.",
            abrigo=self.abrigo
        )

        dados = {
            "animal": outro_animal.id,
            "adotante": self.adotante.id,
            "status": "concluida",
            "termo_assinado": True,
            "observacoes": "Adocao concluida."
        }

        resposta = self.client.post(
            '/api/adocoes/',
            dados,
            format='json'
        )

        self.assertEqual(
            resposta.status_code,
            status.HTTP_201_CREATED
        )

        self.assertEqual(
            resposta.data['status'],
            'concluida'
        )

        outro_animal.refresh_from_db()

        self.assertEqual(
            outro_animal.status,
            Animal.Status.ADOTADO
        )

        self.assertEqual(Adocao.objects.count(), 2)





