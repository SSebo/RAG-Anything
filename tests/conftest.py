import sys
import hashlib
from unittest.mock import MagicMock

# Create mocks
lightrag_mock = MagicMock()
lightrag_utils_mock = MagicMock()

# Mock compute_mdhash_id to behave like the real one (prefix + md5)
def mock_compute_mdhash_id(content, prefix=""):
    return prefix + hashlib.md5(content.encode()).hexdigest()

lightrag_utils_mock.compute_mdhash_id = mock_compute_mdhash_id
lightrag_utils_mock.logger = MagicMock()

# Apply mocks to sys.modules
sys.modules["lightrag"] = lightrag_mock
sys.modules["lightrag.utils"] = lightrag_utils_mock
sys.modules["lightrag.lightrag"] = MagicMock()
sys.modules["lightrag.llm"] = MagicMock()
sys.modules["lightrag.kg"] = MagicMock()
sys.modules["lightrag.operate"] = MagicMock()
# Explicitly mock shared_storage as it is imported inside methods
sys.modules["lightrag.kg.shared_storage"] = MagicMock()

# Also mock 'dotenv' as it might be missing in test env
sys.modules["dotenv"] = MagicMock()
sys.modules["tqdm"] = MagicMock()
sys.modules["fastapi"] = MagicMock()
sys.modules["uvicorn"] = MagicMock()
sys.modules["magic_pdf"] = MagicMock()
