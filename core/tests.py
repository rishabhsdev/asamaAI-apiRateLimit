from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient


class HelloThrottleTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='u', password='p')
        self.client = APIClient()
        # Obtain token
        res = self.client.post('/api/token/', {'username': 'u', 'password': 'p'}, format='json')
        self.assertEqual(res.status_code, 200)
        token = res.data['access']
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')

    def test_rate_limit_five_per_minute(self):
        for i in range(5):
            res = self.client.get('/api/hello/')
            self.assertEqual(res.status_code, 200)
        res = self.client.get('/api/hello/')
        self.assertEqual(res.status_code, 429)

# Create your tests here.
