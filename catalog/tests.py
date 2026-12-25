from django.test import Client, SimpleTestCase
from django.urls import reverse


class CatalogTests(SimpleTestCase):
    def test_home_shows_course_count(self):
        response = self.client.get(reverse('catalog:home'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context['total_courses'], 3)

    def test_detail_and_404(self):
        self.assertContains(self.client.get('/courses/101/'), 'DTI412')
        self.assertEqual(self.client.get('/courses/999/').status_code, 404)

    def test_search_matches_title_or_code(self):
        def codes(q):
            context = self.client.get('/courses/', {'q': q}).context
            return [c['code'] for c in context['courses']]
        self.assertEqual(codes('react'), ['DTI305'])
        self.assertEqual(codes('dti201'), ['DTI201'])
        self.assertEqual(codes('zzz'), [])

    def test_inquiry_validation(self):
        bad = self.client.post('/inquiry/', {'student_name': '', 'email': 'x', 'message': ''})
        self.assertEqual(len(bad.context['errors']), 3)
        good = self.client.post('/inquiry/', {'student_name': 'Jane', 'email': 'j@example.com', 'message': 'Hi'})
        self.assertContains(good, 'Inquiry Processed Successfully!')

    def test_inquiry_requires_csrf_token(self):
        client = Client(enforce_csrf_checks=True)
        self.assertEqual(client.post('/inquiry/', {}).status_code, 403)
