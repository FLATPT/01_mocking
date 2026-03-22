import pytest


from src.webshop.shopingcart import ShoppingCart
from src.webshop.item import Item
from src.webshop.database import Database

# 1. Vi lägger till en item i en tom kundvagnen
# 2. Vi lägger till när det redan finn saker i kundvagnen
# 3. Vi lägger til fler av samma saker

@pytest.fixture
def seeds():
    return Item("blandade fröer",25)

@pytest.fixture
def empty_cart():
    return ShoppingCart()

@pytest.fixture
def db(mocker):
    mock_db = mocker.Mock(spec=Database)
    mock_db.add_item_to_cart.return_value = None
    return mock_db


@pytest.fixture
def cart(db):
    c = ShoppingCart()
    c.set_database(db)
    c.add_item("Spade", 50)
    return c


def test_add_item_to_empty_cart(mocker, seeds, empty_cart):

    #Arrange
    mock_database = mocker.Mock(spec=Database)
    mock_database.add_item_to_cart.return_value = None
    empty_cart.set_database(mock_database)

    #Act
    empty_cart.add_item(seeds.name, seeds.price)

    #Assert
    mock_database.add_item_to_cart.assert_called_once()
    mock_database.add_item_to_cart.assert_called_once_with(seeds.name, seeds.price)


def test_add_item_to_cart(mocker, db, seeds, cart):

    #Arrange
    cart.set_database(db)

    # TODO: Vi behöver få fram ett sätt för att kolla upp hur många saker som finns i kundvagnen
    expected_call_count = 1+1

    #Act
    cart.add_item(seeds.name, seeds.price)

    #Assert

    actual_call_count = db.add_item_to_cart.call_count
    assert actual_call_count == expected_call_count
    db.add_item_to_cart.assert_called_with(seeds.name, seeds.price)

