import re
from datetime import date, time

from django.contrib.auth import get_user_model
from django.test import Client, TestCase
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

    def test_anonymous_edit_and_delete_pages_redirect_to_login(self):
        task = Task.objects.create(owner=self.alice, title='Alice task')

        for name in ('task_edit', 'task_delete'):
            response = self.client.get(reverse(name, args=[task.pk]))
            self.assertRedirects(
                response,
                f"{reverse('login')}?next={reverse(name, args=[task.pk])}",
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
        self.assertFalse(task.is_completed)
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

    def test_owner_can_edit_task_and_completion_and_owner_are_not_editable(self):
        task = Task.objects.create(
            owner=self.alice,
            title='Old title',
            course='Old course',
            is_completed=True,
        )
        self.login(self.alice)
        edit_url = reverse('task_edit', args=[task.pk])

        response = self.client.get(edit_url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context['form']['title'].value(), 'Old title')

        response = self.client.post(
            edit_url,
            {
                'title': 'Updated title',
                'course': 'Biology',
                'due_date': '2026-12-10',
                'due_time': '14:30',
                'description': 'Updated details.',
                'owner': self.bob.pk,
                'is_completed': 'false',
            },
        )

        self.assertRedirects(response, reverse('task_list'))
        task.refresh_from_db()
        self.assertEqual(task.title, 'Updated title')
        self.assertEqual(task.course, 'Biology')
        self.assertEqual(task.due_date, date(2026, 12, 10))
        self.assertEqual(task.due_time, time(14, 30))
        self.assertEqual(task.description, 'Updated details.')
        self.assertEqual(task.owner, self.alice)
        self.assertTrue(task.is_completed)
        self.assertContains(self.client.get(reverse('task_list')), 'Updated title')

    def test_invalid_task_edit_does_not_save(self):
        task = Task.objects.create(owner=self.alice, title='Keep this title')
        self.login(self.alice)

        response = self.client.post(
            reverse('task_edit', args=[task.pk]),
            {'title': '', 'course': 'Biology'},
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn('title', response.context['form'].errors)
        task.refresh_from_db()
        self.assertEqual(task.title, 'Keep this title')
        self.assertEqual(task.course, '')

    def test_task_edit_and_delete_controls_are_shown_in_both_sections(self):
        pending = Task.objects.create(owner=self.alice, title='Pending task')
        completed = Task.objects.create(
            owner=self.alice,
            title='Completed task',
            is_completed=True,
        )
        self.login(self.alice)

        response = self.client.get(reverse('task_list'))

        for task in (pending, completed):
            self.assertContains(response, reverse('task_edit', args=[task.pk]))
            self.assertContains(response, reverse('task_delete', args=[task.pk]))

    def test_another_user_cannot_view_or_edit_task(self):
        task = Task.objects.create(owner=self.alice, title='Private task')
        self.login(self.bob)

        response = self.client.get(reverse('task_edit', args=[task.pk]))
        self.assertEqual(response.status_code, 404)
        self.assertNotIn(b'Private task', response.content)

        response = self.client.post(
            reverse('task_edit', args=[task.pk]),
            {'title': 'Changed by Bob'},
        )
        self.assertEqual(response.status_code, 404)
        self.assertNotIn(b'Private task', response.content)

        task.refresh_from_db()
        self.assertEqual(task.title, 'Private task')
        self.assertEqual(task.owner, self.alice)

    def test_owner_can_delete_task_after_confirmation(self):
        task = Task.objects.create(owner=self.alice, title='Remove this task')
        self.login(self.alice)
        delete_url = reverse('task_delete', args=[task.pk])

        response = self.client.get(delete_url)

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Remove this task')
        self.assertTrue(Task.objects.filter(pk=task.pk).exists())

        response = self.client.post(delete_url)

        self.assertRedirects(response, reverse('task_list'))
        self.assertFalse(Task.objects.filter(pk=task.pk).exists())
        self.assertNotContains(self.client.get(reverse('task_list')), 'Remove this task')

    def test_another_user_cannot_view_or_delete_task(self):
        task = Task.objects.create(owner=self.alice, title='Private task')
        self.login(self.bob)
        delete_url = reverse('task_delete', args=[task.pk])

        response = self.client.get(delete_url)
        self.assertEqual(response.status_code, 404)
        self.assertNotIn(b'Private task', response.content)

        response = self.client.post(delete_url)
        self.assertEqual(response.status_code, 404)
        self.assertNotIn(b'Private task', response.content)
        self.assertTrue(Task.objects.filter(pk=task.pk, owner=self.alice).exists())

    def test_edit_and_delete_unknown_task_return_404(self):
        self.login(self.alice)

        for name in ('task_edit', 'task_delete'):
            response = self.client.get(reverse(name, args=[99999]))
            self.assertEqual(response.status_code, 404)

    def test_edit_and_delete_reject_unsupported_methods(self):
        task = Task.objects.create(owner=self.alice, title='Keep this task')
        self.login(self.alice)

        for name in ('task_edit', 'task_delete'):
            response = self.client.put(reverse(name, args=[task.pk]))
            self.assertEqual(response.status_code, 405)

        self.assertTrue(Task.objects.filter(pk=task.pk).exists())

    def test_delete_requires_csrf_token(self):
        task = Task.objects.create(owner=self.alice, title='CSRF protected task')
        csrf_client = Client(enforce_csrf_checks=True)
        csrf_client.login(username=self.alice.username, password=self.password)
        delete_url = reverse('task_delete', args=[task.pk])
        confirmation = csrf_client.get(delete_url)
        self.assertEqual(confirmation.status_code, 200)

        response = csrf_client.post(delete_url)

        self.assertEqual(response.status_code, 403)
        self.assertTrue(Task.objects.filter(pk=task.pk).exists())

        token_match = re.search(
            rb'name="csrfmiddlewaretoken" value="([^"]+)"',
            confirmation.content,
        )
        self.assertIsNotNone(token_match)
        response = csrf_client.post(
            delete_url,
            {'csrfmiddlewaretoken': token_match.group(1).decode()},
        )

        self.assertRedirects(response, reverse('task_list'))
        self.assertFalse(Task.objects.filter(pk=task.pk).exists())

    def test_edit_requires_csrf_token(self):
        task = Task.objects.create(owner=self.alice, title='Original title')
        csrf_client = Client(enforce_csrf_checks=True)
        csrf_client.login(username=self.alice.username, password=self.password)
        edit_url = reverse('task_edit', args=[task.pk])
        edit_page = csrf_client.get(edit_url)

        response = csrf_client.post(
            edit_url,
            {'title': 'Changed title'},
        )

        self.assertEqual(response.status_code, 403)
        task.refresh_from_db()
        self.assertEqual(task.title, 'Original title')

        token_match = re.search(
            rb'name="csrfmiddlewaretoken" value="([^"]+)"',
            edit_page.content,
        )
        self.assertIsNotNone(token_match)
        response = csrf_client.post(
            edit_url,
            {
                'csrfmiddlewaretoken': token_match.group(1).decode(),
                'title': 'Changed title',
            },
        )

        self.assertRedirects(response, reverse('task_list'))
        task.refresh_from_db()
        self.assertEqual(task.title, 'Changed title')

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

    def test_owner_can_complete_task_and_it_moves_to_completed(self):
        task = Task.objects.create(owner=self.alice, title='Essay')
        pending_task = Task.objects.create(owner=self.alice, title='Read chapter')

        self.login(self.alice)
        response = self.client.post(reverse('task_complete', args=[task.pk]))

        self.assertRedirects(response, reverse('task_list'))
        task.refresh_from_db()
        self.assertTrue(task.is_completed)

        response = self.client.get(reverse('task_list'))
        self.assertContains(response, '<h2>Pending</h2>', html=True)
        self.assertContains(response, '<h2>Completed</h2>', html=True)
        self.assertEqual(list(response.context['pending_tasks']), [pending_task])
        self.assertEqual(list(response.context['completed_tasks']), [task])
        self.assertContains(response, 'Mark complete', count=1)

    def test_completed_status_persists_across_fresh_requests(self):
        task = Task.objects.create(owner=self.alice, title='Essay')
        self.login(self.alice)
        self.client.post(reverse('task_complete', args=[task.pk]))

        task.refresh_from_db()
        self.assertTrue(task.is_completed)
        page = self.client.get(reverse('task_list'))
        self.assertEqual(list(page.context['pending_tasks']), [])
        self.assertEqual(list(page.context['completed_tasks']), [task])
        self.assertNotContains(page, 'Mark complete')

    def test_another_user_cannot_complete_task(self):
        task = Task.objects.create(owner=self.alice, title='Alice essay')
        self.login(self.bob)

        response = self.client.post(reverse('task_complete', args=[task.pk]))

        self.assertEqual(response.status_code, 404)
        self.assertNotIn(b'Alice essay', response.content)
        task.refresh_from_db()
        self.assertFalse(task.is_completed)
        self.assertNotContains(
            self.client.get(reverse('task_list')),
            'Alice essay',
        )

    def test_anonymous_completion_redirects_to_login(self):
        task = Task.objects.create(owner=self.alice, title='Essay')

        response = self.client.post(reverse('task_complete', args=[task.pk]))

        self.assertRedirects(
            response,
            f"{reverse('login')}?next={reverse('task_complete', args=[task.pk])}",
        )
        task.refresh_from_db()
        self.assertFalse(task.is_completed)

    def test_completion_route_rejects_get(self):
        task = Task.objects.create(owner=self.alice, title='Essay')
        self.login(self.alice)

        response = self.client.get(reverse('task_complete', args=[task.pk]))

        self.assertEqual(response.status_code, 405)
        task.refresh_from_db()
        self.assertFalse(task.is_completed)

    def test_completion_form_requires_csrf_token(self):
        task = Task.objects.create(owner=self.alice, title='Essay')
        csrf_client = Client(enforce_csrf_checks=True)
        csrf_client.login(username=self.alice.username, password=self.password)
        url = reverse('task_complete', args=[task.pk])

        response = csrf_client.post(url)

        self.assertEqual(response.status_code, 403)
        task.refresh_from_db()
        self.assertFalse(task.is_completed)

        page = csrf_client.get(reverse('task_list'))
        token_match = re.search(
            rb'name="csrfmiddlewaretoken" value="([^"]+)"',
            page.content,
        )
        self.assertIsNotNone(token_match)
        response = csrf_client.post(
            url,
            {'csrfmiddlewaretoken': token_match.group(1).decode()},
        )

        self.assertRedirects(response, reverse('task_list'))
        task.refresh_from_db()
        self.assertTrue(task.is_completed)
