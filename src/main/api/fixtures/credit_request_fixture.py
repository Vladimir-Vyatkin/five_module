import pytest
from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.create_user_request import CreateUserRequest


@pytest.fixture
def credit_user_request(api_manager):
    random_user = RandomModelGenerator.generate(CreateUserRequest)
    user_request = CreateUserRequest(
        username=random_user.username,
        password=random_user.password,
        role="ROLE_CREDIT_SECRET"
    )
    api_manager.admin_steps.create_user(user_request)
    return user_request