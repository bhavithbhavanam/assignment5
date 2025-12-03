import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from fastapi.testclient import TestClient
from ..controllers import orders
import pytest
from ..models import models

@pytest.fixture
def client(mocker):
    from api.main import app
    return TestClient(app)

@pytest.fixture
def db_session(mocker):
    return mocker.Mock()


def test_create_order(client, db_session):
    # Create a sample order
    order_data = {
        "customer_name": "John Doe",
        "description": "Test order"
    }

    order_object = models.Order(**order_data)

    # Call the create function
    created_order = orders.create(db_session, order_object)

    # Assertions
    assert created_order is not None
    assert created_order.customer_name == "John Doe"
    assert created_order.description == "Test order"
