import pytest
from src.services.comfyui_client import ComfyUIClient
from unittest.mock import patch

@pytest.fixture
def comfyui_client():
    return ComfyUIClient(base_url="http://localhost:5000")

def test_send_prompt_success(comfyui_client):
    prompt = "A beautiful sunset over the mountains"
    with patch('src.services.comfyui_client.requests.post') as mock_post:
        mock_post.return_value.status_code = 200
        mock_post.return_value.json.return_value = {"image_url": "http://example.com/image.png"}
        
        response = comfyui_client.send_prompt(prompt)
        
        assert response['image_url'] == "http://example.com/image.png"
        mock_post.assert_called_once_with(
            "http://localhost:5000/generate",
            json={"prompt": prompt}
        )

def test_send_prompt_failure(comfyui_client):
    prompt = "A beautiful sunset over the mountains"
    with patch('src.services.comfyui_client.requests.post') as mock_post:
        mock_post.return_value.status_code = 500
        
        with pytest.raises(Exception) as excinfo:
            comfyui_client.send_prompt(prompt)
        
        assert "Failed to generate image" in str(excinfo.value)
        mock_post.assert_called_once_with(
            "http://localhost:5000/generate",
            json={"prompt": prompt}
        )