from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse


class AccountTests(TestCase):
    def register(self, username, role='student', password='Strong-pass-927'):
        return self.client.post(
            reverse('register'),
            {
                'username': username,
                'role': role,
                'password1': password,
                'password2': password,
            },
        )

    def test_root_redirects_to_login(self):
        response = self.client.get('/')

        self.assertRedirects(response, reverse('login'))

    def test_student_and_lecturer_registration_saves_roles_and_hashed_passwords(self):
        student = self.register('student_user', 'student')
        lecturer = self.register('lecturer_user', 'lecturer')

        self.assertRedirects(student, reverse('login'))
        self.assertRedirects(lecturer, reverse('login'))
        User = get_user_model()
        student_user = User.objects.get(username='student_user')
        lecturer_user = User.objects.get(username='lecturer_user')
        self.assertEqual(student_user.role, 'student')
        self.assertEqual(lecturer_user.role, 'lecturer')
        self.assertNotEqual(student_user.password, 'Strong-pass-927')
        self.assertTrue(student_user.check_password('Strong-pass-927'))
        self.assertTrue(lecturer_user.check_password('Strong-pass-927'))

    def test_duplicate_username_invalid_password_and_mismatch_create_no_account(self):
        self.register('duplicate', 'student')
        before = get_user_model().objects.count()

        duplicate = self.client.post(reverse('register'), {
            'username': 'duplicate',
            'role': 'lecturer',
            'password1': 'Strong-pass-927',
            'password2': 'Strong-pass-927',
        })
        mismatch = self.client.post(reverse('register'), {
            'username': 'mismatch',
            'role': 'student',
            'password1': 'Strong-pass-927',
            'password2': 'Different-pass-927',
        })
        weak = self.client.post(reverse('register'), {
            'username': 'weak',
            'role': 'student',
            'password1': '123',
            'password2': '123',
        })

        self.assertEqual(duplicate.status_code, 200)
        self.assertIn('username', duplicate.context['form'].errors)
        self.assertEqual(mismatch.status_code, 200)
        self.assertIn('password2', mismatch.context['form'].errors)
        self.assertEqual(weak.status_code, 200)
        self.assertTrue(weak.context['form'].errors)
        self.assertEqual(get_user_model().objects.count(), before)

    def test_valid_login_reaches_account_and_invalid_login_is_generic(self):
        self.register('login_user', 'lecturer')
        valid = self.client.post(reverse('login'), {
            'username': 'login_user',
            'password': 'Strong-pass-927',
        })
        self.assertRedirects(valid, reverse('account'))
        response = self.client.get(reverse('account'))
        self.assertContains(response, 'Lecturer')

        self.client.logout()
        invalid = self.client.post(reverse('login'), {
            'username': 'login_user',
            'password': 'wrong-password',
        })
        self.assertEqual(invalid.status_code, 200)
        self.assertContains(invalid, 'Please enter a correct username and password')
        self.assertNotIn('_auth_user_id', self.client.session)

    def test_role_persists_after_reload_relogin_and_is_isolated_per_account(self):
        self.register('alice', 'student')
        self.register('bob', 'lecturer')
        User = get_user_model()
        alice = User.objects.get(username='alice')
        bob = User.objects.get(username='bob')

        self.assertTrue(self.client.login(username='alice', password='Strong-pass-927'))
        self.assertContains(self.client.get(reverse('account')), 'Student')
        self.assertContains(self.client.get(reverse('account')), 'Student')
        self.client.post(reverse('logout'))
        self.assertTrue(self.client.login(username='alice', password='Strong-pass-927'))
        self.assertContains(self.client.get(reverse('account')), 'Student')
        self.client.post(reverse('logout'))

        self.assertTrue(self.client.login(username='bob', password='Strong-pass-927'))
        bob_page = self.client.get(reverse('account'))
        self.assertContains(bob_page, 'Lecturer')
        self.assertNotContains(bob_page, 'Student')
        self.assertContains(self.client.get(reverse('account')), 'Lecturer')
        self.client.post(reverse('logout'))
        self.assertTrue(self.client.login(username='bob', password='Strong-pass-927'))
        self.assertContains(self.client.get(reverse('account')), 'Lecturer')

        self.assertNotEqual(alice.role, bob.role)

    def test_anonymous_account_request_redirects_to_login_without_account_data(self):
        response = self.client.get(reverse('account'))
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('account')}")
