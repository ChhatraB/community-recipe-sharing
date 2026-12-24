
from django.test import TestCase
from django.contrib.auth import get_user_model
from .models import Category, Recipe


class RecipeModelTests(TestCase):

    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="testuser",
            password="TestPassword123!"
        )

        self.category = Category.objects.create(
            name="Breakfast"
        )

        self.recipe = Recipe.objects.create(
            author=self.user,
            category=self.category,
            title="Quick Egg Toast",
            description="A quick breakfast recipe.",
            ingredients="Bread and eggs",
            instructions="Toast bread and cook eggs.",
            cooking_time=10,
            servings=2
        )

    def test_category_creation(self):
        self.assertEqual(self.category.name, "Breakfast")

    def test_recipe_creation(self):
        self.assertEqual(self.recipe.title, "Quick Egg Toast")
        self.assertEqual(self.recipe.cooking_time, 10)
        self.assertEqual(self.recipe.servings, 2)

    def test_recipe_author(self):
        self.assertEqual(self.recipe.author, self.user)

    def test_recipe_category(self):
        self.assertEqual(self.recipe.category, self.category)

    def test_recipe_database_storage(self):
        self.assertTrue(
            Recipe.objects.filter(title="Quick Egg Toast").exists()
        )


class RecipePageTests(TestCase):

    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="pageuser",
            password="TestPassword123!"
        )

        self.category = Category.objects.create(
            name="Breakfast"
        )

        self.recipe = Recipe.objects.create(
            author=self.user,
            category=self.category,
            title="Quick Egg Toast",
            description="A quick breakfast recipe.",
            ingredients="Bread and eggs",
            instructions="Toast bread and cook eggs.",
            cooking_time=10,
            servings=2
        )

    def test_homepage_loads(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_homepage_displays_recipe(self):
        response = self.client.get("/")
        self.assertContains(response, "Quick Egg Toast")

    def test_recipe_detail_page(self):
        response = self.client.get(
            f"/recipe/{self.recipe.pk}/"
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Quick Egg Toast")

    def test_nonexistent_recipe(self):
        response = self.client.get("/recipe/99999/")
        self.assertEqual(response.status_code, 404)


class RecipeCRUDTests(TestCase):

    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="cruduser",
            password="TestPassword123!"
        )

        self.category = Category.objects.create(
            name="Breakfast"
        )

        self.recipe = Recipe.objects.create(
            author=self.user,
            category=self.category,
            title="Original Recipe",
            description="A test recipe.",
            ingredients="Bread and eggs",
            instructions="Toast bread and cook eggs.",
            cooking_time=10,
            servings=2
        )

        self.client.force_login(self.user)

        self.recipe_data = {
            "title": "Updated Recipe",
            "description": "A delicious breakfast.",
            "category": self.category.pk,
            "ingredients": "Bread and eggs",
            "instructions": "Toast bread and cook eggs.",
            "cooking_time": 15,
            "servings": 2
        }

    def test_create_recipe(self):
        response = self.client.post(
            "/recipe/add/",
            self.recipe_data
        )
        self.assertEqual(response.status_code, 302)
        self.assertTrue(
            Recipe.objects.filter(
                title="Updated Recipe",
                author=self.user
            ).exists()
        )

    def test_edit_recipe(self):
        response = self.client.post(
            f"/recipe/{self.recipe.pk}/edit/",
            self.recipe_data
        )
        self.assertEqual(response.status_code, 302)
        self.recipe.refresh_from_db()
        self.assertEqual(
            self.recipe.title, "Updated Recipe"
        )
        self.assertEqual(self.recipe.cooking_time, 15)

    def test_delete_confirmation(self):
        response = self.client.get(
            f"/recipe/{self.recipe.pk}/delete/"
        )
        self.assertEqual(response.status_code, 200)
        self.assertTrue(
            Recipe.objects.filter(
                pk=self.recipe.pk
            ).exists()
        )

    def test_delete_recipe(self):
        response = self.client.post(
            f"/recipe/{self.recipe.pk}/delete/"
        )
        self.assertEqual(response.status_code, 302)
        self.assertFalse(
            Recipe.objects.filter(
                pk=self.recipe.pk
            ).exists()
        )

    def test_create_recipe_success_message(self):
        response = self.client.post(
            "/recipe/add/",
            self.recipe_data,
            follow=True
        )
        self.assertContains(
            response,
            "Recipe created successfully."
        )

    def test_edit_recipe_success_message(self):
        response = self.client.post(
            f"/recipe/{self.recipe.pk}/edit/",
            self.recipe_data,
            follow=True
        )
        self.assertContains(
            response,
            "Recipe updated successfully."
        )

    def test_delete_recipe_success_message(self):
        response = self.client.post(
            f"/recipe/{self.recipe.pk}/delete/",
            follow=True
        )
        self.assertContains(
            response,
            "Recipe deleted successfully."
        )


class RecipeAuthenticationTests(TestCase):

    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="authuser",
            password="TestPassword123!"
        )

        self.category = Category.objects.create(
            name="Breakfast"
        )

        self.recipe = Recipe.objects.create(
            author=self.user,
            category=self.category,
            title="Authentication Test Recipe",
            description="A test recipe.",
            ingredients="Bread and eggs",
            instructions="Toast bread and cook eggs.",
            cooking_time=10,
            servings=2
        )

    def test_login_page_loads(self):
        response = self.client.get("/accounts/login/")
        self.assertEqual(response.status_code, 200)

    def test_anonymous_user_cannot_create(self):
        response = self.client.get("/recipe/add/")
        self.assertRedirects(
            response,
            "/accounts/login/?next=/recipe/add/"
        )

    def test_anonymous_user_cannot_edit(self):
        url = f"/recipe/{self.recipe.pk}/edit/"
        response = self.client.get(url)
        self.assertRedirects(
            response,
            f"/accounts/login/?next={url}"
        )

    def test_anonymous_user_cannot_delete(self):
        url = f"/recipe/{self.recipe.pk}/delete/"
        response = self.client.get(url)
        self.assertRedirects(
            response,
            f"/accounts/login/?next={url}"
        )

    def test_authenticated_user_can_access_create(self):
        self.client.force_login(self.user)
        response = self.client.get("/recipe/add/")
        self.assertEqual(response.status_code, 200)


class RecipeSecurityTests(TestCase):

    def setUp(self):
        self.owner = get_user_model().objects.create_user(
            username="recipeowner",
            password="TestPassword123!"
        )

        self.other_user = get_user_model().objects.create_user(
            username="otheruser",
            password="TestPassword123!"
        )

        self.category = Category.objects.create(
            name="Breakfast"
        )

        self.recipe = Recipe.objects.create(
            author=self.owner,
            category=self.category,
            title="Protected Recipe",
            description="A test recipe.",
            ingredients="Bread and eggs",
            instructions="Toast bread and cook eggs.",
            cooking_time=10,
            servings=2
        )

        self.recipe_data = {
            "title": "Unauthorised Change",
            "description": "Modified recipe.",
            "category": self.category.pk,
            "ingredients": "Bread",
            "instructions": "Toast bread.",
            "cooking_time": 20,
            "servings": 4
        }

    def test_other_user_cannot_access_edit(self):
        self.client.force_login(self.other_user)
        response = self.client.get(
            f"/recipe/{self.recipe.pk}/edit/"
        )
        self.assertEqual(response.status_code, 404)

    def test_other_user_cannot_edit_recipe(self):
        self.client.force_login(self.other_user)
        response = self.client.post(
            f"/recipe/{self.recipe.pk}/edit/",
            self.recipe_data
        )
        self.assertEqual(response.status_code, 404)
        self.recipe.refresh_from_db()
        self.assertEqual(
            self.recipe.title, "Protected Recipe"
        )

    def test_other_user_cannot_access_delete(self):
        self.client.force_login(self.other_user)
        response = self.client.get(
            f"/recipe/{self.recipe.pk}/delete/"
        )
        self.assertEqual(response.status_code, 404)

    def test_other_user_cannot_delete_recipe(self):
        self.client.force_login(self.other_user)
        response = self.client.post(
            f"/recipe/{self.recipe.pk}/delete/"
        )
        self.assertEqual(response.status_code, 404)
        self.assertTrue(
            Recipe.objects.filter(pk=self.recipe.pk).exists()
        )

    def test_anonymous_post_cannot_create(self):
        count = Recipe.objects.count()
        response = self.client.post(
            "/recipe/add/", self.recipe_data
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Recipe.objects.count(), count)

    def test_anonymous_post_cannot_edit(self):
        response = self.client.post(
            f"/recipe/{self.recipe.pk}/edit/",
            self.recipe_data
        )
        self.assertEqual(response.status_code, 302)
        self.recipe.refresh_from_db()
        self.assertEqual(
            self.recipe.title, "Protected Recipe"
        )

    def test_anonymous_post_cannot_delete(self):
        response = self.client.post(
            f"/recipe/{self.recipe.pk}/delete/"
        )
        self.assertEqual(response.status_code, 302)
        self.assertTrue(
            Recipe.objects.filter(pk=self.recipe.pk).exists()
        )


class RecipeFormValidationTests(TestCase):

    def setUp(self):
        from .forms import RecipeForm

        self.form_class = RecipeForm

        self.category = Category.objects.create(
            name="Breakfast"
        )

        self.valid_data = {
            "title": "Healthy Breakfast",
            "description": "A nutritious breakfast.",
            "category": self.category.pk,
            "ingredients": "Bread and eggs",
            "instructions": "Toast bread and cook eggs.",
            "cooking_time": 10,
            "servings": 2
        }

    def test_valid_recipe_form(self):
        form = self.form_class(data=self.valid_data)
        self.assertTrue(form.is_valid())

    def test_empty_title(self):
        self.valid_data["title"] = ""
        form = self.form_class(data=self.valid_data)
        self.assertFalse(form.is_valid())
        self.assertIn("title", form.errors)

    def test_zero_cooking_time(self):
        self.valid_data["cooking_time"] = 0
        form = self.form_class(data=self.valid_data)
        self.assertFalse(form.is_valid())
        self.assertIn("cooking_time", form.errors)

    def test_negative_cooking_time(self):
        self.valid_data["cooking_time"] = -5
        form = self.form_class(data=self.valid_data)
        self.assertFalse(form.is_valid())
        self.assertIn("cooking_time", form.errors)

    def test_zero_servings(self):
        self.valid_data["servings"] = 0
        form = self.form_class(data=self.valid_data)
        self.assertFalse(form.is_valid())
        self.assertIn("servings", form.errors)

    def test_negative_servings(self):
        self.valid_data["servings"] = -2
        form = self.form_class(data=self.valid_data)
        self.assertFalse(form.is_valid())
        self.assertIn("servings", form.errors)

    def test_empty_ingredients(self):
        self.valid_data["ingredients"] = ""
        form = self.form_class(data=self.valid_data)
        self.assertFalse(form.is_valid())
        self.assertIn("ingredients", form.errors)

    def test_empty_instructions(self):
        self.valid_data["instructions"] = ""
        form = self.form_class(data=self.valid_data)
        self.assertFalse(form.is_valid())
        self.assertIn("instructions", form.errors)


class RecipeSearchTests(TestCase):
    """Test public recipe search and category filtering."""

    @classmethod
    def setUpTestData(cls):
        cls.user = get_user_model().objects.create_user(
            username="searchuser"
        )

        cls.breakfast = Category.objects.create(
            name="Breakfast"
        )

        cls.dinner = Category.objects.create(
            name="Dinner"
        )

        cls.toast = Recipe.objects.create(
            author=cls.user,
            category=cls.breakfast,
            title="Quick Egg Toast",
            description="A nutritious morning meal.",
            ingredients="Bread, eggs and butter",
            instructions="Toast bread and cook eggs.",
            cooking_time=10,
            servings=2
        )

        cls.curry = Recipe.objects.create(
            author=cls.user,
            category=cls.dinner,
            title="Chickpea Curry",
            description="A delicious spicy meal.",
            ingredients="Chickpeas, tomatoes and salt",
            instructions="Cook all ingredients together.",
            cooking_time=30,
            servings=4
        )

    def test_unfiltered_recipe_listing(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["result_count"], 2)
        self.assertCountEqual(
            response.context["recipes"],
            [self.toast, self.curry]
        )

    def test_search_by_title(self):
        response = self.client.get("/", {"q": "Toast"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            list(response.context["recipes"]),
            [self.toast]
        )

    def test_case_insensitive_search(self):
        response = self.client.get("/", {"q": "CHICKPEA"})
        self.assertEqual(
            list(response.context["recipes"]),
            [self.curry]
        )

    def test_search_by_ingredients(self):
        response = self.client.get("/", {"q": "salt"})
        self.assertEqual(
            list(response.context["recipes"]),
            [self.curry]
        )

    def test_search_by_description(self):
        response = self.client.get("/", {"q": "nutritious"})
        self.assertEqual(
            list(response.context["recipes"]),
            [self.toast]
        )

    def test_category_filtering(self):
        response = self.client.get(
            "/", {"category": self.dinner.pk}
        )
        self.assertEqual(
            list(response.context["recipes"]),
            [self.curry]
        )

    def test_combined_search_and_category(self):
        response = self.client.get(
            "/",
            {"q": "meal", "category": self.breakfast.pk}
        )
        self.assertEqual(
            list(response.context["recipes"]),
            [self.toast]
        )

    def test_no_matching_recipes(self):
        response = self.client.get("/", {"q": "xyz123"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["result_count"], 0)
        self.assertContains(
            response, "No matching recipes found."
        )

    def test_invalid_category_handling(self):
        for category in ("invalid", "-1", "999999"):
            with self.subTest(category=category):
                response = self.client.get(
                    "/", {"category": category}
                )
                self.assertEqual(response.status_code, 200)
                self.assertEqual(
                    response.context["result_count"], 2
                )
                self.assertEqual(
                    response.context["selected_category"], ""
                )

    def test_search_whitespace_handling(self):
        response = self.client.get("/", {"q": "  toast  "})
        self.assertEqual(
            response.context["search_query"], "toast"
        )
        self.assertEqual(
            list(response.context["recipes"]),
            [self.toast]
        )

    def test_filter_values_retained(self):
        response = self.client.get(
            "/",
            {"q": "curry", "category": self.dinner.pk}
        )
        self.assertEqual(
            response.context["search_query"], "curry"
        )
        self.assertEqual(
            response.context["selected_category"],
            str(self.dinner.pk)
        )

    def test_clear_filters(self):
        response = self.client.get(
            "/", {"q": "", "category": ""}
        )
        self.assertEqual(response.context["result_count"], 2)
        self.assertEqual(response.context["search_query"], "")
        self.assertEqual(
            response.context["selected_category"], ""
        )
