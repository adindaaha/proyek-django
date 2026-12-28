from django.contrib.auth import get_user_model
from django.test import TestCase
from .models import Post


class PostModelTest(TestCase):
    def setUp(self):
        User = get_user_model()
        self.user = User.objects.create_user(
            username='adinda_test',
            password='password123'
        )
        self.post = Post.objects.create(
            author=self.user,
            title='Judul Test Post',
            text='Ini adalah isi teks untuk testing model Post.'
        )

    def test_post_str(self):
        self.assertEqual(str(self.post), 'Judul Test Post')

    def test_post_publish(self):
        self.assertIsNone(self.post.published_date)
        self.post.publish()
        self.assertIsNotNone(self.post.published_date)