#!/usr/bin/env python3
"""
Create sample documents for testing
"""

from services.integrations.mock_ocr import create_sample_documents

if __name__ == "__main__":
    create_sample_documents(3)
    print("✅ Sample documents created")
