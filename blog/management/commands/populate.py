import random

from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from datetime import datetime
from django.utils import timezone
from blog.models import Post


class Command(BaseCommand):

    help = 'Cria postagens fictícias para testes'

    def handle(self, *args, **options):

        # Verifica se já existem postagens
        if Post.objects.exists():
            self.stdout.write(
                self.style.WARNING(
                    'Já existem postagens cadastradas. Nada foi criado!'
                )
            )
            return

        # Recupera os usuários cadastrados
        User = get_user_model()
        users = list(User.objects.all())

        # Verifica se existem usuários
        if not users:
            self.stdout.write(
                self.style.ERROR(
                    'Nenhum usuário cadastrado!'
                )
            )
            return

        # Dados fictícios
        posts = [
            {
                'title': 'Por que o café não compila?',
                'summary': 'Uma análise profunda sobre a cafeína e o código.',
                'textbody': 'Porque faltou Java! Descubra como transformar 3 xícaras de espresso em 500 linhas de código sem bugs (ou quase isso).',
            },
            {
                'title': 'O mistério do "Funciona na minha máquina"',
                'summary': 'Um clássico do desenvolvimento de software.',
                'textbody': 'Se funciona na sua máquina, a solução é simples: vamos enviar a sua máquina para o cliente e colocá-la em produção!',
            },
            {
                'title': 'A vida secreta do CSS',
                'summary': 'Tentando centralizar uma div desde 1995.',
                'textbody': 'Adicionei margin: auto, position: absolute, flexbox e grid. A div continua no canto superior esquerdo e a página agora tem scroll infinito.',
            },
            {
                'title': '1001 maneiras de nomear variáveis',
                'summary': 'De temp1 a data_final_oficial_v2_final.',
                'textbody': 'Pesquisas apontam que 90% do tempo de um programador é gasto pensando em nomes para variáveis e os outros 10% caçando um ponto e vírgula.',
            },
            {
                'title': 'O ataque das 30 abas do Stack Overflow',
                'summary': 'Como resolver um erro colando código sem ler.',
                'textbody': 'Copiou, colou, funcionou! Ninguém sabe o motivo, nem o autor do código, mas o importante é dar commit antes que quebre de novo.',
            },
            {
                'title': 'Existem 10 tipos de pessoas no mundo',
                'summary': 'Uma piada binária para aquecer o coração.',
                'textbody': 'As que entendem código binário e as que não entendem. E as que não esperavam que essa piada estivesse na base 3!',
            },
        ]

        # Cria as postagens
        for data in posts:

            randon_image = random.randint(1, 100)
            post = Post.objects.create(
                user_id=random.choice(users),
                title=data['title'],
                created_at=self.random_date(),
                summary=data['summary'],
                textbody=data['textbody'],
                thumbnail=f'https://picsum.photos/800/450?random={randon_image}',
                is_active=True,
                is_deleted=False,
            )

            self.stdout.write(
                self.style.SUCCESS(
                    f'Post criado: {post.title} (ID: {post.id})'
                )
            )

        self.stdout.write(
            self.style.SUCCESS(
                'População concluída com sucesso!'
            )
        )

    @staticmethod
    def random_date(start_date="2026-01-01 00:00:00"):

        start = datetime.strptime(start_date, "%Y-%m-%d %H:%M:%S")
        now = datetime.now()

        random_timestamp = random.randint(
            int(start.timestamp()),
            int(now.timestamp())
        )

        return timezone.make_aware(
            datetime.fromtimestamp(random_timestamp)
        )
