from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from core.models import Category, Project, ProjectImage, BlogPost

class Command(BaseCommand):
    help = 'Populate database with sample data'

    def handle(self, *args, **options):
        # Create categories with French translations
        civil_category, _ = Category.objects.get_or_create(
            name='Civil Engineering',
            defaults={
                'slug': 'civil-engineering', 
                'description': 'Infrastructure and construction projects',
                'name_fr': 'Génie Civil',
                'description_fr': 'Projets d\'infrastructure et de construction'
            }
        )

        # Update category with French if exists
        if civil_category and not civil_category.name_fr:
            civil_category.name_fr = 'Génie Civil'
            civil_category.description_fr = 'Projets d\'infrastructure et de construction'
            civil_category.save()

        # Create additional categories
        bridge_category, _ = Category.objects.get_or_create(
            name='Bridges',
            defaults={
                'slug': 'bridges',
                'description': 'Bridge design and construction',
                'name_fr': 'Ponts',
                'description_fr': 'Conception et construction de ponts'
            }
        )

        building_category, _ = Category.objects.get_or_create(
            name='Buildings',
            defaults={
                'slug': 'buildings',
                'description': 'Commercial and residential buildings',
                'name_fr': 'Bâtiments',
                'description_fr': 'Bâtiments commerciaux et résidentiels'
            }
        )

        # Create user if not exists
        user, created = User.objects.get_or_create(
            username='admin',
            defaults={'email': 'admin@macostasarl.com', 'is_staff': True, 'is_superuser': True}
        )
        if created:
            user.set_password('admin123')
            user.save()

        # Create sample projects with French translations
        projects_data = [
            {
                'title': 'Highway Construction Project',
                'title_fr': 'Projet de Construction Routière',
                'slug': 'highway-construction',
                'description': 'Major highway construction project connecting urban centers with modern infrastructure.',
                'description_fr': 'Grand projet de construction routière reliant les centres urbains avec une infrastructure moderne.',
                'client': 'Government of Cameroon',
                'location': 'Douala, Cameroon',
                'status': 'completed',
                'start_date': '2023-01-15',
                'end_date': '2024-06-30',
                'budget': 50000000.00,
                'funding': 'World Bank & Government of Cameroon',
                'funding_fr': 'Banque Mondiale & Gouvernement du Cameroun',
                'featured_image': 'projects/bridge-construction-services.jpg'
            },
            {
                'title': 'Bridge Rehabilitation',
                'title_fr': 'Réhabilitation de Pont',
                'slug': 'bridge-rehabilitation',
                'description': 'Complete rehabilitation of aging bridge infrastructure to ensure safety and longevity.',
                'description_fr': 'Réhabilitation complète de l\'infrastructure ponts vieillissants pour assurer sécurité et longévité.',
                'client': 'Ministry of Transport',
                'location': 'Yaoundé, Cameroon',
                'status': 'in_progress',
                'start_date': '2024-03-01',
                'end_date': '2025-02-28',
                'budget': 25000000.00,
                'funding': 'African Development Bank',
                'funding_fr': 'Banque Africaine de Développement',
                'featured_image': 'projects/bridge-construction-services_MTkWBeA.jpg'
            },
            {
                'title': 'Residential Complex Development',
                'title_fr': 'Développement du Complexe Résidentiel',
                'slug': 'residential-complex',
                'description': 'Modern residential complex with sustainable building practices and community amenities.',
                'description_fr': 'Complexe résidentiel moderne avec des pratiques de construction durables et des équipements communautaires.',
                'client': 'Private Developer',
                'location': 'Bamenda, Cameroon',
                'status': 'planning',
                'start_date': '2024-09-01',
                'end_date': '2026-08-31',
                'budget': 75000000.00,
                'funding': 'Private Investment',
                'funding_fr': 'Investissement Privé',
                'featured_image': 'projects/Screenshot_2024-04-04_154938.png'
            }
        ]

        for project_data in projects_data:
            # Extract French fields
            title_fr = project_data.pop('title_fr', None)
            description_fr = project_data.pop('description_fr', None)
            funding = project_data.pop('funding', '')
            funding_fr = project_data.pop('funding_fr', '')
            
            project, created = Project.objects.get_or_create(
                slug=project_data['slug'],
                defaults={
                    **project_data,
                    'category': civil_category
                }
            )
            # Update French fields if project exists
            if not created:
                project.title_fr = title_fr
                project.description_fr = description_fr
                project.funding = funding
                project.funding_fr = funding_fr
                project.save()
            elif created:
                project.funding = funding
                project.funding_fr = funding_fr
                project.save()
            
            if created:
                self.stdout.write(f'Created project: {project.title}')

        # Create sample blog posts with French translations
        blog_data = [
            {
                'title': 'Advances in Sustainable Construction',
                'title_fr': 'Avancées dans la Construction Durable',
                'slug': 'sustainable-construction-advances',
                'content': 'Exploring the latest technologies and methodologies in sustainable construction practices. The construction industry is evolving rapidly with new materials, green technologies, and innovative approaches that minimize environmental impact while maximizing efficiency and durability.',
                'content_fr': 'Exploration des dernières technologies et méthodologies dans les pratiques de construction durable. L\'industrie de la construction évolue rapidement avec de nouveaux matériaux, des technologies vertes et des approches innovantes qui minimisent l\'impact environnemental tout en maximisant l\'efficacité et la durabilité.',
                'featured_image': 'blog/cantilever-bridge.jpg',
                'is_published': True
            },
            {
                'title': 'Infrastructure Development in Africa',
                'title_fr': 'Développement des Infrastructures en Afrique',
                'slug': 'infrastructure-africa',
                'content': 'The role of civil engineering in driving economic development across the African continent. From roads and bridges to modern buildings, infrastructure development is key to unlocking Africa\'s economic potential and improving quality of life for millions.',
                'content_fr': 'Le rôle du génie civil dans le développement économique à travers le continent africain. Des routes aux ponts en passant par les bâtiments modernes, le développement des infrastructures est la clé pour libérer le potentiel économique de l\'Afrique et améliorer la qualité de vie de millions de personnes.',
                'featured_image': 'blog/concrete-mix-ratio.jpg',
                'is_published': True
            },
            {
                'title': 'Modern Bridge Engineering Techniques',
                'title_fr': 'Techniques Modernes de Construction de Ponts',
                'slug': 'modern-bridge-engineering',
                'content': 'An in-depth look at modern bridge engineering techniques and technologies. Learn about the latest advancements in bridge design, materials, and construction methods that ensure safety and longevity.',
                'content_fr': 'Un regard approfondi sur les techniques et technologies modernes de construction de ponts. Découvrez les dernières avancées en conception de ponts, matériaux et méthodes de construction qui garantissent sécurité et longévité.',
                'featured_image': 'blog/types-of-dam.png',
                'is_published': True
            },
            {
                'title': 'Concrete Technology Innovations',
                'title_fr': 'Innovations en Technologie du Béton',
                'slug': 'concrete-technology',
                'content': 'Exploring innovations in concrete technology that are revolutionizing the construction industry. From self-healing concrete to high-performance mixes, discover the future of building materials.',
                'content_fr': 'Exploration des innovations en technologie du béton qui révolutionnent l\'industrie de la construction. Du béton auto-cicatrisant aux mélanges haute performance, découvre le futur des matériaux de construction.',
                'featured_image': 'blog/download.jpg',
                'is_published': True
            }
        ]

        for blog_item in blog_data:
            # Extract French fields
            title_fr = blog_item.pop('title_fr', None)
            content_fr = blog_item.pop('content_fr', None)
            
            post, created = BlogPost.objects.get_or_create(
                slug=blog_item['slug'],
                defaults={
                    **blog_item,
                    'author': user,
                    'title_fr': title_fr,
                    'content_fr': content_fr
                }
            )
            # Update French fields if post exists
            if not created and title_fr:
                post.title_fr = title_fr
                post.content_fr = content_fr
                post.save()
            
            if created:
                post.categories.add(civil_category)
                self.stdout.write(f'Created blog post: {post.title}')

        self.stdout.write(self.style.SUCCESS('Sample data populated successfully!'))