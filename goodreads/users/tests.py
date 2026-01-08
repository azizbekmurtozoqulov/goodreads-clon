from django.contrib.auth import get_user
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class RegistrationTestCase(TestCase):
    def test_user_account_is_created(self):
        # 1. URL oxiriga / qo'shildi
        self.client.post(
            "/users/register/",
            data={
                "username": "azizbek",
                "first_name": "Azizbek",
                "last_name": "Murtozoqulov",
                "email": "azizmurtozoqulovv@gmail.com",
                "password": "samepassword"
            }
        )

        user = User.objects.get(username="azizbek")

        self.assertEqual(user.first_name, "Azizbek")
        self.assertEqual(user.last_name, "Murtozoqulov")
        self.assertEqual(user.email, "azizmurtozoqulovv@gmail.com")
        # 2. Parolni tekshirish mantiqi to'g'irlandi
        self.assertNotEqual(user.password, "samepassword")
        self.assertTrue(user.check_password("samepassword"))

    def test_required_fields(self):
        # 3. reverse("username") xato edi, to'g'ri URL nomi qo'yildi
        response = self.client.post(
            reverse("users:register"),
            data={
                "first_name": "Azizbek",
                "email": "azizmurtozoqulovv@gmail.com"
            }
        )

        user_count = User.objects.count()
        self.assertEqual(user_count, 0)
        # 4. Form xatolari context ichidagi "form" kaliti orqali tekshiriladi
        self.assertFormError(response, "form", "username", "This field is required.")
        self.assertFormError(response, "form", "password", "This field is required.")

    def test_invalid_email(self):
        # 5. URL oxiriga / qo'shildi
        response = self.client.post(
            "/users/register/",
            data={
                "username": "azizbek2", # Unique username xatosi chiqmasligi uchun boshqa ism
                "first_name": "Azizbek",
                "last_name": "Murtozoqulov",
                "email": "invalid_email",
                "password": "samepassword"
            }
        )

        user_count = User.objects.count()
        self.assertEqual(user_count, 0)
        self.assertFormError(response, "form", "email", "Enter a valid email address.")

    def test_unique_username(self):
        # 6. Avval foydalanuvchi yaratib olinadi
        user = User.objects.create_user(username="azizbek", password="somepassword")

        # 7. Xuddi shu username bilan qayta post qilinadi
        response = self.client.post(
            "/users/register/",
            data={
                "username": "azizbek",
                "first_name": "Azizbek",
                "last_name": "Murtozoqulov",
                "email": "new_email@gmail.com", # Email to'g'ri bo'lsin
                "password": "samepassword"
            }
        )

        user_count = User.objects.count()
        self.assertEqual(user_count, 1) # Faqat 1ta foydalanuvchi qolishi kerak
        self.assertFormError(response, "form", "username", "A user with that username already exists.")


class LoginTestCase(TestCase):
    def test_successful_login(self):

        self.client.post(
            reverse("users:login"),
            data={
                "username": "azizbek",
                "password": "somepass"
            }
        )

        user = get_user(self.client)

        self.assertTrue(user.is_authenticated)

    def test_wrong_credentials(self):


        self.client.post(
            reverse("users:login"),
            data={
                "username": "wrong_username",
                "password": "somepass"
            }
        )

        user = get_user(self.client)
        self.assertFalse(user.is_authenticated)

        self.client.post(
            reverse("users:login"),
            data={
                "username": "wrong_username",
                "password": "somepass"
            }
        )

        user = get_user(self.client)
        self.assertFalse(user.is_authenticated)

    def test_logout(self):



        self.client.get(reverse("users:logout"))
        self.client.logout()

        user = get_user(self.client)
        self.assertFalse(user.is_authenticated)



class ProfileTestCase(TestCase):
    def test_login_required(self):
        response = self.client.get(reverse("users:profile"))

        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, reverse("users:login") + "?next=/users/profile/")

    def test_profile_details(self):

        user = User.objects.create(
            username="jakhongir",
            first_name="Jakhongir",
            last_name="Rakhmonov",
            email="jrahmonov@gmail.com"
        )
        user.set_password("somepass")
        user.save()

        self.client.login(username="jakhongir", password="somepass")

        response = self.client.get(reverse("users:profile"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, user.username)
        self.assertContains(response, user.first_name)
        self.assertContains(response, user.last_name)
        self.assertContains(response, user.email)
