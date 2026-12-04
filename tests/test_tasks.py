import re
from datetime import date, time

from django.contrib.auth import get_user_model
from django.db import connection
from django.db.migrations.executor import MigrationExecutor
from django.test import Client, TestCase, TransactionTestCase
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

    def test_priority_defaults_to_medium_when_not_selected(self):
        self.login(self.alice)
        create_url = reverse('task_create')

        response = self.client.get(create_url)
        self.assertEqual(
            response.context['form']['priority'].value(),
            Task.Priority.MEDIUM,
        )

        response = self.client.post(create_url, {'title': 'Default priority'})

        self.assertRedirects(response, reverse('task_list'))
        task = Task.objects.get(owner=self.alice, title='Default priority')
        self.assertEqual(task.priority, Task.Priority.MEDIUM)
        self.assertContains(
            self.client.get(reverse('task_list')),
            '<strong>Priority:</strong> Medium',
            html=True,
        )

    def test_owner_can_change_priority_and_it_persists_on_fresh_request(self):
        task = Task.objects.create(
            owner=self.alice,
            title='Priority task',
            priority=Task.Priority.LOW,
        )
        self.login(self.alice)
        edit_url = reverse('task_edit', args=[task.pk])

        response = self.client.get(edit_url)
        self.assertEqual(
            response.context['form']['priority'].value(),
            Task.Priority.LOW,
        )

        response = self.client.post(edit_url, {
            'title': task.title,
            'priority': Task.Priority.HIGH,
        })

        self.assertRedirects(response, reverse('task_list'))
        task.refresh_from_db()
        self.assertEqual(task.priority, Task.Priority.HIGH)
        self.assertContains(
            self.client.get(reverse('task_list')),
            '<strong>Priority:</strong> High',
            html=True,
        )

    def test_priority_is_displayed_for_pending_and_completed_tasks(self):
        Task.objects.create(
            owner=self.alice,
            title='Low pending task',
            priority=Task.Priority.LOW,
        )
        Task.objects.create(
            owner=self.alice,
            title='High completed task',
            priority=Task.Priority.HIGH,
            is_completed=True,
        )
        self.login(self.alice)

        response = self.client.get(reverse('task_list'))

        self.assertContains(
            response,
            '<strong>Priority:</strong> Low',
            html=True,
        )
        self.assertContains(
            response,
            '<strong>Priority:</strong> High',
            html=True,
        )

    def test_invalid_priority_does_not_change_task(self):
        task = Task.objects.create(
            owner=self.alice,
            title='Valid task',
            priority=Task.Priority.LOW,
        )
        self.login(self.alice)

        response = self.client.post(
            reverse('task_edit', args=[task.pk]),
            {'title': task.title, 'priority': 'urgent'},
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn('priority', response.context['form'].errors)
        task.refresh_from_db()
        self.assertEqual(task.priority, Task.Priority.LOW)

    def test_owner_can_edit_task_and_completion_and_owner_are_not_editable(self):
        task = Task.objects.create(
            owner=self.alice,
            title='Old title',
            course='Old course',
            is_completed=True,
            priority=Task.Priority.HIGH,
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
        self.assertEqual(task.priority, Task.Priority.HIGH)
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
        task = Task.objects.create(
            owner=self.alice,
            title='Private task',
            priority=Task.Priority.HIGH,
        )
        self.login(self.bob)

        response = self.client.get(reverse('task_edit', args=[task.pk]))
        self.assertEqual(response.status_code, 404)
        self.assertNotIn(b'Private task', response.content)

        response = self.client.post(
            reverse('task_edit', args=[task.pk]),
            {'title': 'Changed by Bob', 'priority': Task.Priority.LOW},
        )
        self.assertEqual(response.status_code, 404)
        self.assertNotIn(b'Private task', response.content)

        task.refresh_from_db()
        self.assertEqual(task.title, 'Private task')
        self.assertEqual(task.owner, self.alice)
        self.assertEqual(task.priority, Task.Priority.HIGH)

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

    def test_search_matches_title_case_insensitively_for_owner_only(self):
        Task.objects.create(owner=self.alice, title='Study Biology')
        Task.objects.create(owner=self.alice, title='Write essay')
        Task.objects.create(owner=self.bob, title='Study Biology')
        self.login(self.alice)

        response = self.client.get(reverse('task_list'), {'q': 'biology'})

        self.assertContains(response, 'Study Biology')
        self.assertNotContains(response, 'Write essay')
        self.assertContains(response, 'value="biology"')

    def test_course_and_status_filters_combine(self):
        Task.objects.create(
            owner=self.alice, title='Essay', course='English', is_completed=False
        )
        Task.objects.create(
            owner=self.alice, title='Essay done', course='English', is_completed=True
        )
        Task.objects.create(
            owner=self.alice,
            title='Essay lab',
            course='Science',
            is_completed=False,
        )
        Task.objects.create(
            owner=self.alice, title='Lab', course='Science', is_completed=False
        )
        self.login(self.alice)

        response = self.client.get(reverse('task_list'), {
            'q': 'essay',
            'course': 'English',
            'status': 'Pending',
        })

        self.assertEqual(list(response.context['pending_tasks']), [
            Task.objects.get(owner=self.alice, title='Essay')
        ])
        self.assertEqual(list(response.context['completed_tasks']), [])
        self.assertContains(response, 'Pending')
        self.assertNotContains(response, 'Essay done')
        self.assertNotContains(response, 'Essay lab')
        self.assertNotContains(response, 'Lab')
        self.assertContains(response, 'English')

    def test_course_filter_only_returns_selected_course(self):
        english_task = Task.objects.create(
            owner=self.alice, title='English essay', course='English'
        )
        science_task = Task.objects.create(
            owner=self.alice, title='Science essay', course='Science'
        )
        self.login(self.alice)

        response = self.client.get(reverse('task_list'), {'course': 'English'})

        self.assertEqual(list(response.context['pending_tasks']), [english_task])
        self.assertEqual(list(response.context['completed_tasks']), [])
        self.assertContains(response, 'English essay')
        self.assertNotContains(response, 'Science essay')
        self.assertEqual(response.context['filter_form']['course'].value(), 'English')

    def test_completed_status_shows_only_completed_section(self):
        Task.objects.create(owner=self.alice, title='Pending')
        completed = Task.objects.create(
            owner=self.alice, title='Completed', is_completed=True
        )
        self.login(self.alice)

        response = self.client.get(reverse('task_list'), {'status': 'Completed'})

        self.assertFalse(response.context['show_pending'])
        self.assertTrue(response.context['show_completed'])
        self.assertEqual(list(response.context['completed_tasks']), [completed])
        self.assertNotContains(response, '<h2>Pending</h2>', html=True)
        self.assertContains(response, '<h2>Completed</h2>', html=True)

    def test_pending_tasks_order_dated_before_undated(self):
        undated = Task.objects.create(owner=self.alice, title='Undated')
        later = Task.objects.create(
            owner=self.alice, title='Later', due_date=date(2026, 12, 20)
        )
        earlier = Task.objects.create(
            owner=self.alice, title='Earlier', due_date=date(2026, 12, 10)
        )
        self.login(self.alice)

        response = self.client.get(reverse('task_list'))

        self.assertEqual(
            list(response.context['pending_tasks']),
            [earlier, later, undated],
        )

    def test_empty_search_has_clear_feedback_and_retained_term(self):
        Task.objects.create(owner=self.alice, title='Essay')
        self.login(self.alice)

        response = self.client.get(reverse('task_list'), {'q': 'missing'})

        self.assertContains(response, 'No tasks match your search and filters.')
        self.assertContains(response, 'value="missing"')

    def test_invalid_course_and_status_produce_field_errors_and_no_results(self):
        Task.objects.create(owner=self.alice, title='Essay', course='English')
        self.login(self.alice)

        response = self.client.get(reverse('task_list'), {
            'course': 'Stale course',
            'status': 'Unknown',
        })

        self.assertTrue(response.context['filter_form'].errors)
        self.assertIn('course', response.context['filter_form'].errors)
        self.assertIn('status', response.context['filter_form'].errors)
        self.assertEqual(list(response.context['pending_tasks']), [])
        self.assertEqual(list(response.context['completed_tasks']), [])
        self.assertContains(response, 'No task results are shown')

    def test_course_choices_and_results_exclude_other_accounts(self):
        Task.objects.create(owner=self.alice, title='Alice essay', course='English')
        Task.objects.create(owner=self.bob, title='Bob essay', course='Secret Science')
        self.login(self.alice)

        response = self.client.get(reverse('task_list'), {'q': 'essay'})

        self.assertContains(response, 'Alice essay')
        self.assertNotContains(response, 'Bob essay')
        self.assertContains(response, 'English')
        self.assertNotContains(response, 'Secret Science')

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


class TaskPriorityMigrationTests(TransactionTestCase):
    def test_existing_tasks_are_backfilled_to_medium(self):
        migration_from = [('tasks', '0002_task_is_completed')]
        migration_to = [('tasks', '0003_task_priority')]

        executor = MigrationExecutor(connection)
        executor.migrate(migration_from)
        self.addCleanup(self.restore_latest_migrations)

        old_apps = executor.loader.project_state(migration_from).apps
        User = old_apps.get_model('accounts', 'User')
        TaskModel = old_apps.get_model('tasks', 'Task')
        owner = User.objects.create(
            username='legacy-priority-owner',
            password='unused',
            role='student',
        )
        task = TaskModel.objects.create(owner_id=owner.pk, title='Legacy task')

        executor = MigrationExecutor(connection)
        executor.migrate(migration_to)
        new_apps = executor.loader.project_state(migration_to).apps
        MigratedTask = new_apps.get_model('tasks', 'Task')

        self.assertEqual(
            MigratedTask.objects.get(pk=task.pk).priority,
            'medium',
        )

    def restore_latest_migrations(self):
        executor = MigrationExecutor(connection)
        executor.migrate(executor.loader.graph.leaf_nodes())
