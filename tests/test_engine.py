from crystal.models.provider import ProviderResult
from crystal.reasoning.engine import CrystalEngine


class DisabledProvider:
    configured = False


class FakeProvider:
    configured = True

    def __init__(self):
        self.last_history = None

    def complete(self, system_prompt, history, message):
        self.last_history = history
        return ProviderResult(
            text=f"Model answer to: {message}",
            provider="test",
            model="test-model",
        )


def test_calculation_works_without_language_model():
    engine = CrystalEngine(provider=DisabledProvider())
    assert "144" in engine.respond("calculate 12 * 12", [])


def test_general_message_uses_language_model():
    provider = FakeProvider()
    engine = CrystalEngine(provider=provider)
    assert engine.respond("Explain photosynthesis", []) == "Model answer to: Explain photosynthesis"


def test_model_receives_conversation_history():
    provider = FakeProvider()
    engine = CrystalEngine(provider=provider)
    history = [{"role": "user", "content": "My name is Alex"}]
    engine.respond("What is my name?", history)
    assert provider.last_history == history


def test_no_provider_is_explained_honestly():
    engine = CrystalEngine(provider=DisabledProvider())
    answer = engine.respond("Tell me about the solar system", [])
    assert "language model" in answer
