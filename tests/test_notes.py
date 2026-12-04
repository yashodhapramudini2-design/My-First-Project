import re

from django.contrib.auth import get_user_model
from django.test import Client, TestCase
from django.urls import reverse

from notes.models import Note, Tag


class NoteTests(TestCase):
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

    def test_anonymous_note_pages_redirect_to_login(self):
        for name in ('note_list', 'note_create'):
            response = self.client.get(reverse(name))
            self.assertRedirects(
                response,
                f"{reverse('login')}?next={reverse(name)}",
            )

    def test_note_creation_form_requires_csrf_token(self):
        csrf_client = Client(enforce_csrf_checks=True)
        csrf_client.login(username=self.alice.username, password=self.password)
        url = reverse('note_create')

        response = csrf_client.post(
            url,
            {'title': 'Study notes', 'content': 'Notes content'},
        )

        self.assertEqual(response.status_code, 403)
        self.assertEqual(Note.objects.count(), 0)

        page = csrf_client.get(url)
        token_match = re.search(
            rb'name="csrfmiddlewaretoken" value="([^"]+)"',
            page.content,
        )
        self.assertIsNotNone(token_match)
        response = csrf_client.post(
            url,
            {
                'title': 'Study notes',
                'content': 'Notes content',
                'csrfmiddlewaretoken': token_match.group(1).decode(),
            },
        )

        self.assertRedirects(response, reverse('note_list'))
        self.assertEqual(Note.objects.count(), 1)

    def test_title_and_content_are_required(self):
        self.login(self.alice)
        response = self.client.post(reverse('note_create'), {})
        self.assertEqual(response.status_code, 200)
        self.assertIn('title', response.context['form'].errors)
        self.assertIn('content', response.context['form'].errors)
        self.assertEqual(Note.objects.count(), 0)

    def test_optional_course_and_tags_can_be_empty(self):
        self.login(self.alice)
        response = self.client.post(
            reverse('note_create'),
            {
                'title': 'Reading notes',
                'content': 'Chapter summary',
                'tags': ' ,  , ',
            },
        )
        self.assertRedirects(response, reverse('note_list'))
        note = Note.objects.get(owner=self.alice)
        self.assertEqual(note.course, '')
        self.assertEqual(note.tags.count(), 0)

    def test_valid_note_saves_owner_course_and_trimmed_tags(self):
        self.login(self.alice)
        bob_tag = Tag.objects.create(owner=self.bob, name='exam')
        response = self.client.post(
            reverse('note_create'),
            {
                'title': 'Photosynthesis',
                'content': 'Light reactions produce ATP.',
                'course': 'Biology 101',
                'tags': ' biology, exam , biology, ',
                'owner': self.bob.pk,
            },
        )
        self.assertRedirects(response, reverse('note_list'))
        note = Note.objects.get(owner=self.alice)
        self.assertEqual(note.title, 'Photosynthesis')
        self.assertEqual(note.content, 'Light reactions produce ATP.')
        self.assertEqual(note.course, 'Biology 101')
        self.assertFalse(Note.objects.filter(owner=self.bob).exists())
        self.assertEqual(
            set(note.tags.values_list('name', flat=True)),
            {'biology', 'exam'},
        )
        self.assertNotIn(bob_tag, note.tags.all())
        self.assertEqual(Tag.objects.filter(owner=self.alice).count(), 2)

        page = self.client.get(reverse('note_list'))
        self.assertContains(page, 'Photosynthesis')
        self.assertContains(page, 'Biology 101')
        self.assertContains(page, 'Light reactions produce ATP.')
        self.assertContains(page, 'biology')
        self.assertContains(page, 'exam')

    def test_lists_and_tags_are_owner_isolated(self):
        alice_tag = Tag.objects.create(owner=self.alice, name='alice-tag')
        bob_tag = Tag.objects.create(owner=self.bob, name='bob-tag')
        alice_note = Note.objects.create(
            owner=self.alice, title='Alice note', content='Alice content'
        )
        bob_note = Note.objects.create(
            owner=self.bob, title='Bob note', content='Bob content'
        )
        alice_note.tags.add(alice_tag)
        bob_note.tags.add(bob_tag)

        self.login(self.alice)
        alice_page = self.client.get(reverse('note_list'))
        self.assertContains(alice_page, 'Alice note')
        self.assertContains(alice_page, 'alice-tag')
        self.assertNotContains(alice_page, 'Bob note')
        self.assertNotContains(alice_page, 'bob-tag')

        self.login(self.bob)
        bob_page = self.client.get(reverse('note_list'))
        self.assertContains(bob_page, 'Bob note')
        self.assertContains(bob_page, 'bob-tag')
        self.assertNotContains(bob_page, 'Alice note')
        self.assertNotContains(bob_page, 'alice-tag')

    def test_saved_note_persists_across_fresh_requests(self):
        self.login(self.alice)
        self.client.post(
            reverse('note_create'),
            {'title': 'Persistent note', 'content': 'Still here', 'tags': 'history'},
        )
        self.client.logout()
        self.client.login(username=self.alice.username, password=self.password)
        page = self.client.get(reverse('note_list'))
        self.assertContains(page, 'Persistent note')
        self.assertContains(page, 'Still here')
        self.assertContains(page, 'history')
