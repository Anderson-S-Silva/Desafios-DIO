from app.translator import translate_text

def test_translation_mock(monkeypatch):
    def mock_post(url, headers=None, json=None):
        class MockResponse:
            def raise_for_status(self): pass
            def json(self): return [{'translations': [{'text': 'teste traduzido'}]}]
        return MockResponse()
    monkeypatch.setattr('requests.post', mock_post)
    result = translate_text('test', 'pt')
    assert result == 'teste traduzido'
