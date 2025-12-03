from unittest.mock import MagicMock
from ..controllers import resources
from ..models import models, schemas

def test_create_resource():
    # Arrange
    db = MagicMock()
    resource_create = schemas.ResourceCreate(item="Bread", amount=100)
    
    # Act
    created_resource = resources.create(db, resource_create)
    
    # Assert
    assert created_resource.item == "Bread"
    assert created_resource.amount == 100
    db.add.assert_called_once()
    db.commit.assert_called_once()
    db.refresh.assert_called_once()

def test_read_all_resources():
    # Arrange
    db = MagicMock()
    mock_resources = [
        models.Resource(id=1, item="Bread", amount=100),
        models.Resource(id=2, item="Cheese", amount=50)
    ]
    db.query.return_value.all.return_value = mock_resources
    
    # Act
    result = resources.read_all(db)
    
    # Assert
    assert len(result) == 2
    assert result[0].item == "Bread"
    assert result[1].item == "Cheese"

def test_read_one_resource():
    # Arrange
    db = MagicMock()
    mock_resource = models.Resource(id=1, item="Bread", amount=100)
    db.query.return_value.filter.return_value.first.return_value = mock_resource
    
    # Act
    result = resources.read_one(db, 1)
    
    # Assert
    assert result.id == 1
    assert result.item == "Bread"

def test_update_resource():
    # Arrange
    db = MagicMock()
    resource_update = schemas.ResourceUpdate(item="Whole Wheat Bread", amount=120)
    mock_query = db.query.return_value.filter.return_value
    mock_query.first.return_value = models.Resource(id=1, item="Whole Wheat Bread", amount=120)
    
    # Act
    result = resources.update(db, 1, resource_update)
    
    # Assert
    mock_query.update.assert_called_once()
    db.commit.assert_called_once()
    assert result.item == "Whole Wheat Bread"
    assert result.amount == 120

def test_delete_resource():
    # Arrange
    db = MagicMock()
    mock_query = db.query.return_value.filter.return_value
    
    # Act
    response = resources.delete(db, 1)
    
    # Assert
    mock_query.delete.assert_called_once()
    db.commit.assert_called_once()
    assert response.status_code == 204
