from django.core.management.base import BaseCommand
from campaigns.models import Campaign
from decimal import Decimal

class Command(BaseCommand):
    help = 'Load initial campaigns data'

    def handle(self, *args, **kwargs):
        campaigns = [
            {
                'title': 'Помощь детскому дому',
                'description': 'Собираем средства на ремонт и учебные материалы. Детям нужны новые книги, игрушки и оборудование для занятий.',
                'image': 'https://s.ura.news/760/images/news/upload/news/623/560/1052623560/648094_Kipely_Kurgan_detskiy_dom_kipelyskiy_detskiy_dom_kipely_250x0_3984.2663.0.0.jpg',
                'goal': Decimal('100000.00'),
                'collected': Decimal('65000.00'),
                'is_active': True,
            },
            {
                'title': 'Поддержка приютов для животных',
                'description': 'Поможем питомцам обрести дом и заботу. Средства нужны на корм, лечение и содержание животных.',
                'image': 'https://takiedela.ru/wp-content/uploads/2019/08/Bezdomnye-zhivotnyae.jpg',
                'goal': Decimal('50000.00'),
                'collected': Decimal('24000.00'),
                'is_active': True,
            },
            {
                'title': 'Лечение для Ани',
                'description': 'Средства на реабилитацию и лекарства. Ане 5 лет, нужна операция и курс восстановления.',
                'image': 'https://opis-cdn.tinkoffjournal.ru/mercury/m-rebenok-v-bolnitse.liqksj..jpg',
                'goal': Decimal('120000.00'),
                'collected': Decimal('90000.00'),
                'is_active': True,
            },
            {
                'title': 'Помощь волонтерам на Черном море',
                'description': 'Собираем средства на ремонт лодок и оборудования для волонтеров, которые помогают очищать побережье.',
                'image': 'https://iy.kommersant.ru/Issues.photo/REGIONS/KRASNODAR_News/2024/12/24/KMO_202204_00155_1_t222_122547.jpg',
                'goal': Decimal('100000.00'),
                'collected': Decimal('65000.00'),
                'is_active': True,
            },
            {
                'title': 'Поддержка домов престарелых',
                'description': 'Поможем старикам обрести дом и заботу. Средства нужны на лекарства, питание и ремонт помещений.',
                'image': 'https://pansiony.ru/upload/iblock/e6b/e6bc9954080a332e1b80c19baf2c8332.jpg',
                'goal': Decimal('50000.00'),
                'collected': Decimal('24000.00'),
                'is_active': True,
            },
            {
                'title': 'Лечение для Димы',
                'description': 'Средства на реабилитацию и лекарства. Диме 8 лет, нужен специальный аппарат для дыхания.',
                'image': 'https://image.mel.fm/i/r/rzPwAYcr4Z/1180.jpg',
                'goal': Decimal('120000.00'),
                'collected': Decimal('90000.00'),
                'is_active': True,
            },
        ]

        for data in campaigns:
            # Используем get_or_create чтобы избежать дублирования
            campaign, created = Campaign.objects.get_or_create(
                title=data['title'],
                defaults=data
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created campaign: {data["title"]}'))
            else:
                self.stdout.write(self.style.WARNING(f'Campaign already exists: {data["title"]}'))

        self.stdout.write(self.style.SUCCESS(f'Successfully loaded {len(campaigns)} campaigns'))