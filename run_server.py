#!/usr/bin/env python
import uvicorn
import os
import sys
from pathlib import Path

# Add project root directory to Python path
sys.path.insert(0, str(Path(__file__).parent))

if __name__ == "__main__":
    port = int(os.getenv("PORT", "8000"))
    uvicorn.run("raganything.server:app", host="0.0.0.0", port=port, reload=False)
