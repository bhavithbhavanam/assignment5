from unittest.mock import MagicMock
from ..controllers import sandwiches
from ..models import models, schemas

def test_create_sandwich():
    # Arrange
    db = MagicMock()
    sandwich_create = schemas.SandwichCreate(sandwich_name="Club Sandwich", price=10.50)
    
    # Act
    created_sandwich = sandwiches.create(db, sandwich_create)
    
    # Assert
    assert created_sandwich.sandwich_name == "Club Sandwich"
    assert created_sandwich.price == 10.50
    db.add.assert_called_once()
    db.commit.assert_called_once()
    db.refresh.assert_called_once()

def test_read_all_sandwiches():
    # Arrange
    db = MagicMock()
    mock_sandwiches = [
        models.Sandwich(id=1, sandwich_name="Club Sandwich", price=10.50),
        models.Sandwich(id=2, sandwich_name="BLT", price=8.00)
    ]
    db.query.return_value.all.return_value = mock_sandwiches
    
    # Act
    result = sandwiches.read_all(db)
    
    # Assert
    assert len(result) == 2
    assert result[0].sandwich_name == "Club Sandwich"
    assert result[1].sandwich_name == "BLT"

def test_read_one_sandwich():
    # Arrange
    db = MagicMock()
    mock_sandwich = models.Sandwich(id=1, sandwich_name="Club Sandwich", price=10.50)
    db.query.return_value.filter.return_value.first.return_value = mock_sandwich
    
    # Act
    result = sandwiches.read_one(db, 1)
    
    # Assert
    assert result.id == 1
    assert result.sandwich_name == "Club Sandwich"

def test_update_sandwich():
    # Arrange
    db = MagicMock()
    sandwich_update = schemas.SandwichUpdate(sandwich_name="Updated Club Sandwich", price=12.00)
    mock_query = db.query.return_value.filter.return_value
    mock_query.first.return_value = models.Sandwich(id=1, sandwich_name="Updated Club Sandwich", price=12.00)
    
    # Act
    result = sandwiches.update(db, 1, sandwich_update)
    
    # Assert
    mock_query.update.assert_called_once()
    db.commit.assert_called_once()
    assert result.sandwich_name == "Updated Club Sandwich"
    assert result.price == 12.00

def test_delete_sandwich():
    # Arrange
    db = MagicMock()
    mock_query = db.query.return_value.filter.return_value
    
    # Act
    response = sandwiches.delete(db, 1)
    
    # Assert
    mock_query.delete.assert_called_once()
    db.commit.assert_called_once()
    assert response.status_code == 204
