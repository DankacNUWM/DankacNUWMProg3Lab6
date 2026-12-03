from django.test import TestCase
from django.urls import reverse, resolve

from .views import HomePageView, ArticleList, ArticleCategoryList, ArticleDetail
from .models import Article, Category


class HomeTests(TestCase):
    def test_home_view_status_code(self):
        url = reverse('home')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)

    def test_home_url_resolves_home_view(self):
        view = resolve('/')
        self.assertEqual(view.func.view_class, HomePageView)

    def test_articles_list_view_status_code(self):
        url = reverse('articles-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)

    def test_articles_list_url_resolves_view(self):
        view = resolve('/articles')
        self.assertEqual(view.func.view_class, ArticleList)

    def test_category_view_status_code(self):
        url = reverse('articles-category-list', args=('name',))
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)

    def test_category_url_resolves_view(self):
        view = resolve('/articles/category/name')
        self.assertEqual(view.func.view_class, ArticleCategoryList)

    def test_article_detail_view_status_code(self):
        category = Category.objects.create(category='Test', slug='test')
        article = Article.objects.create(
            title='Test article',
            slug='test-article',
            category=category
        )
        response = self.client.get(article.get_absolute_url())
        self.assertEqual(response.status_code, 200)

    def test_article_detail_url_resolves_view(self):
        view = resolve('/articles/2026/12/03/test-article')
        self.assertEqual(view.func.view_class, ArticleDetail)