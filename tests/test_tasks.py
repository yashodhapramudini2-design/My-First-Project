from datetime import date, time

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from tasks.models import Task


class TaskTests(TestCase):
    password = 'Strong-pass-927'

    def setUp(self):
        User = get_user_model()
        self.alice = User.objects.create_user(
            username='alice', password=self.password, role='student'
        )
        self.bob = User.objects.create_user(
            username='bob', password=self.password, role='lecturer'
        )

    def login(self, user):
        self.client.login(username=user.username, password=self.password)

    def test_anonymous_task_pages_redirect_to_login(self):
        for name in ('task_list', 'task_create'):
            response = self.client.get(reverse(name))
            self.assertRedirects(
                response,
                f"{reverse('login')}?next={reverse(name)}",
            )

    def test_missing_title_is_rejected_and_renders_error(self):
        self.login(self.alice)
        response = self.client.post(reverse('task_create'), {'title': ''})

        self.assertEqual(response.status_code, 200)
        self.assertIn('title', response.context['form'].errors)
        self.assertEqual(Task.objects.count(), 0)

    def test_daily_task_requires_only_title_and_displays_it(self):
        self.login(self.alice)
        response = self.client.post(
            reverse('task_create'),
            {'title': 'Review flashcards'},
        )

        self.assertRedirects(response, reverse('task_list'))
        task = Task.objects.get()
        self.assertEqual(task.owner, self.alice)
        self.assertEqual(task.title, 'Review flashcards')
        self.assertEqual(task.course, '')
        self.assertIsNone(task.due_date)
        self.assertIsNone(task.due_time)
        self.assertEqual(task.description, '')
        self.assertContains(self.client.get(reverse('task_list')), 'Review flashcards')

    def test_valid_task_saves_and_displays_all_submitted_details(self):
        self.login(self.alice)
        response = self.client.post(
            reverse('task_create'),
            {
                'title': 'Essay',
                'course': 'English 101',
                'due_date': '2026-12-10',
                'due_time': '14:30',
                'description': 'Submit the final draft.',
            },
        )

        self.assertRedirects(response, reverse('task_list'))
        task = Task.objects.get(owner=self.alice)
        self.assertEqual(task.title, 'Essay')
        self.assertEqual(task.course, 'English 101')
        self.assertEqual(task.due_date, date(2026, 12, 10))
        self.assertEqual(task.due_time, time(14, 30))
        self.assertEqual(task.description, 'Submit the final draft.')
        page = self.client.get(reverse('task_list'))
        self.assertContains(page, 'Essay')
        self.assertContains(page, 'English 101')
        self.assertContains(page, 'December 10, 2026')
        self.assertContains(page, '2:30')
        self.assertContains(page, 'Submit the final draft.')

    def test_task_owner_cannot_be_submitted_and_lists_are_isolated(self):
        Task.objects.create(owner=self.alice, title='Alice task')
        Task.objects.create(owner=self.bob, title='Bob task')

        self.login(self.alice)
        alice_page = self.client.get(reverse('task_list'))
        self.assertContains(alice_page, 'Alice task')
        self.assertNotContains(alice_page, 'Bob task')

        self.client.post(
            reverse('task_create'),
            {'title': 'Server-owned task', 'owner': self.bob.pk},
        )
        self.assertTrue(Task.objects.filter(
            owner=self.alice, title='Server-owned task'
        ).exists())
        self.assertFalse(Task.objects.filter(
            owner=self.bob, title='Server-owned task'
        ).exists())

        self.client.logout()
        self.login(self.bob)
        bob_page = self.client.get(reverse('task_list'))
        self.assertContains(bob_page, 'Bob task')
        self.assertNotContains(bob_page, 'Alice task')
