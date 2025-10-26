from rest_framework.test import APITestCase
from rest_framework import status

class AuthTests(APITestCase):
    def test_user_registration_and_login(self):
        register_response = self.client.post('/api/auth/register/', {
            'username': 'john',
            'email': 'john@example.com',
            'password': 'secure123'
        })
        self.assertEqual(register_response.status_code, status.HTTP_201_CREATED)

        login_response = self.client.post('/api/auth/login/', {
            'email': 'john@example.com',
            'password': 'secure123'
        })
        self.assertEqual(login_response.status_code, status.HTTP_200_OK)
        self.assertIn('access', login_response.data)
