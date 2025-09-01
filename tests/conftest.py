"""
Shared pytest fixtures and configuration for the test suite.
"""

import pytest
import tempfile
import shutil
from pathlib import Path
from unittest.mock import Mock, MagicMock


@pytest.fixture
def temp_dir():
    """Create a temporary directory for test files."""
    temp_path = tempfile.mkdtemp()
    yield Path(temp_path)
    shutil.rmtree(temp_path)


@pytest.fixture
def mock_config():
    """Create a mock configuration object."""
    config = Mock()
    config.learning_rate = 0.01
    config.epochs = 100
    config.batch_size = 32
    config.test_size = 0.2
    config.random_state = 42
    return config


@pytest.fixture
def sample_data():
    """Generate sample training data for testing."""
    try:
        import numpy as np
        np.random.seed(42)
        X = np.random.rand(100, 4)
        y = np.random.randint(0, 3, 100)
        return X, y
    except ImportError:
        return [[1, 2, 3, 4]] * 100, [0, 1, 2] * 33 + [0]


@pytest.fixture
def sample_regression_data():
    """Generate sample regression data for testing."""
    try:
        import numpy as np
        np.random.seed(42)
        X = np.random.rand(100, 2)
        y = X[:, 0] * 2 + X[:, 1] * 3 + np.random.normal(0, 0.1, 100)
        return X, y
    except ImportError:
        return [[1, 2]] * 100, [5.0] * 100


@pytest.fixture
def mock_model():
    """Create a mock machine learning model."""
    model = MagicMock()
    model.fit.return_value = model
    model.predict.return_value = [0, 1, 2]
    model.score.return_value = 0.85
    return model


@pytest.fixture
def sample_image():
    """Create a sample image array for computer vision tests."""
    try:
        import numpy as np
        return np.random.randint(0, 256, (28, 28, 1), dtype=np.uint8)
    except ImportError:
        return [[[128]] * 28] * 28


@pytest.fixture
def sample_text_data():
    """Create sample text data for NLP tests."""
    return [
        "This is a positive example.",
        "This is a negative example.",
        "Another positive text sample.",
        "Another negative text sample."
    ]


@pytest.fixture
def mock_file_path(temp_dir):
    """Create a mock file path in temporary directory."""
    file_path = temp_dir / "test_file.txt"
    file_path.write_text("test content")
    return str(file_path)


@pytest.fixture
def cleanup_files():
    """Fixture to track and cleanup files created during tests."""
    created_files = []
    
    def track_file(filepath):
        created_files.append(filepath)
        return filepath
    
    yield track_file
    
    # Cleanup
    for filepath in created_files:
        try:
            Path(filepath).unlink(missing_ok=True)
        except Exception:
            pass