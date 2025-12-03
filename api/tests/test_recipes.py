from unittest.mock import MagicMock
from ..controllers import recipes
from ..models import models, schemas

def test_create_recipe():
    # Arrange
    db = MagicMock()
    recipe_create = schemas.RecipeCreate(sandwich_id=1, resource_id=1, amount=2)
    
    # Act
    created_recipe = recipes.create(db, recipe_create)
    
    # Assert
    assert created_recipe.sandwich_id == 1
    assert created_recipe.resource_id == 1
    assert created_recipe.amount == 2
    db.add.assert_called_once()
    db.commit.assert_called_once()
    db.refresh.assert_called_once()

def test_read_all_recipes():
    # Arrange
    db = MagicMock()
    mock_recipes = [
        models.Recipe(id=1, sandwich_id=1, resource_id=1, amount=2),
        models.Recipe(id=2, sandwich_id=1, resource_id=2, amount=1)
    ]
    db.query.return_value.all.return_value = mock_recipes
    
    # Act
    result = recipes.read_all(db)
    
    # Assert
    assert len(result) == 2
    assert result[0].amount == 2
    assert result[1].amount == 1

def test_read_one_recipe():
    # Arrange
    db = MagicMock()
    mock_recipe = models.Recipe(id=1, sandwich_id=1, resource_id=1, amount=2)
    db.query.return_value.filter.return_value.first.return_value = mock_recipe
    
    # Act
    result = recipes.read_one(db, 1)
    
    # Assert
    assert result.id == 1
    assert result.amount == 2

def test_update_recipe():
    # Arrange
    db = MagicMock()
    recipe_update = schemas.RecipeUpdate(amount=3)
    mock_query = db.query.return_value.filter.return_value
    mock_query.first.return_value = models.Recipe(id=1, sandwich_id=1, resource_id=1, amount=3)
    
    # Act
    result = recipes.update(db, 1, recipe_update)
    
    # Assert
    mock_query.update.assert_called_once()
    db.commit.assert_called_once()
    assert result.amount == 3

def test_delete_recipe():
    # Arrange
    db = MagicMock()
    mock_query = db.query.return_value.filter.return_value
    
    # Act
    response = recipes.delete(db, 1)
    
    # Assert
    mock_query.delete.assert_called_once()
    db.commit.assert_called_once()
    assert response.status_code == 204
