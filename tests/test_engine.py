from crystal.models.provider import ProviderResult
from crystal.reasoning.engine import CrystalEngine


class DisabledProvider:
    configured = False


class FakeProvider:
    configured = True

    def __init__(self):
        self.last_history = None
        self.last_prompt = None

    def complete(self, system_prompt, history, message):
        self.last_history = history
        self.last_prompt = system_prompt
        return ProviderResult(text=f"Model answer to: {message}", provider="test", model="test-model")


def test_calculation_works_without_language_model():
    engine = CrystalEngine(provider=DisabledProvider(), searcher=lambda *_: [])
    assert "144" in engine.respond("calculate 12 * 12", [])


def test_general_message_uses_language_model():
    provider = FakeProvider()
    engine = CrystalEngine(provider=provider, searcher=lambda *_: [])
    assert engine.respond("Explain photosynthesis", []) == "Model answer to: Explain photosynthesis"


def test_model_receives_conversation_history():
    provider = FakeProvider()
    engine = CrystalEngine(provider=provider, searcher=lambda *_: [])
    history = [{"role": "user", "content": "My name is Alex"}]
    engine.respond("What is my name?", history)
    assert provider.last_history == history


def test_fandom_question_triggers_web_search_and_passes_results_to_model():
    provider = FakeProvider()
    calls = []
    def fake_search(query, limit):
        calls.append(query)
        return [{"title": "Official update", "url": "https://example.com/news", "snippet": "A confirmed update."}]
    engine = CrystalEngine(provider=provider, searcher=fake_search)
    answer = engine.respond("What is the latest BLACKPINK news?", [])
    assert calls == ["What is the latest BLACKPINK news?"]
    assert "Official update" in provider.last_prompt
    assert answer == "Model answer to: What is the latest BLACKPINK news?"


def test_no_provider_can_still_show_search_results():
    def fake_search(query, limit):
        return [{"title": "Horizons update", "url": "https://example.com/horizons", "snippet": "New season announced."}]
    engine = CrystalEngine(provider=DisabledProvider(), searcher=fake_search)
    answer = engine.respond("Latest Pokémon Horizons news", [])
    assert "Horizons update" in answer
    assert "https://example.com/horizons" in answer


def test_search_failure_does_not_break_general_chat():
    provider = FakeProvider()
    engine = CrystalEngine(provider=provider, searcher=lambda *_: [])
    assert engine.respond("What happened in K-pop today?", []) == (
        "Model answer to: What happened in K-pop today?\n\n"
        "*Live web search didn't return results this time, so I can't verify the latest updates.*"
    )
