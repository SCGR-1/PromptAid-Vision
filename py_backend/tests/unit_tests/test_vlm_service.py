import pytest
from app.services.vlm_service import VLMServiceManager, ModelType
from app.services.stub_vlm_service import StubVLMService
 
@pytest.fixture
def manager():
    return VLMServiceManager()

@pytest.fixture
def service():
    return StubVLMService()

def test_register_service(manager, service):
    manager.register_service(service)
    assert service.model_name in manager.services
    assert manager.default_service == service.model_name

def test_get_service_existing(manager, service):
    manager.register_service(service)
    assert manager.get_service(service.model_name) == service

def test_get_service_nonexistent(manager, service):
    assert manager.get_service("non_existent") is None

def test_get_default_service(manager, service):
    manager.register_service(service)
    assert manager.get_default_service() == service

def test_get_default_service_none(manager):
    assert manager.get_default_service() is None

def test_get_available_models(manager, service):
    manager.register_service(service)
    assert service.model_name in manager.get_available_models()

#Test cases for stub VLM service
def test_stub_service_initialization(service):
    assert service.model_name == "STUB_MODEL"
    assert service.model_type == ModelType.CUSTOM
    assert service.is_available

def test_stub_service_model_info(service):
    info = service.get_model_info() 
    assert info["name"] == "STUB_MODEL"
    assert info["type"] == "custom"

def test_stub_service_inheritance(service):
    assert isinstance(service, StubVLMService)

#Test cases for ModelType enum
def test_model_type_values():
    assert ModelType.GPT4V.value == "gpt4v"
    assert ModelType.CLAUDE_3_5_SONNET.value == "claude_3_5_sonnet"
    assert ModelType.GEMINI_PRO_VISION.value == "gemini_pro_vision"
    assert ModelType.LLAMA_VISION.value == "llama_vision"
    assert ModelType.CUSTOM.value == "custom"

def test_model_type_enumeration():
    types = list(ModelType)
    assert len(types) > 0
    for model_type in types:
        assert isinstance(model_type, ModelType)
        assert isinstance(model_type.value, str)
    