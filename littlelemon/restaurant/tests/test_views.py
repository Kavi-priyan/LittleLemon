from django.test import RequestFactory, TestCase
from rest_framework.test import APIClient
from restaurant.views import MenuItemsView
from restaurant.models import Menu
from restaurant.serializers import MenuItemSerializer

class MenuViewTest(TestCase):
    def setUp(self):
        self.factory = RequestFactory()
        Menu.objects.create(
            title="Couscous",
            price=25.49,
            inventory=5
        )
        Menu.objects.create(
            title="Tanjia",
            price=15.99,
            inventory=4
        )

    def test_getall(self):
        menuitems = Menu.objects.all()
        serialized_menuitems = MenuItemSerializer(menuitems, many=True)
        request = self.factory.get('restaurant/menu/')
        response = MenuItemsView.as_view()(request)

        self.assertEqual(response.data, serialized_menuitems.data)