import pytest
import asyncio
from src.agent import main as run_sales_manager

@pytest.mark.asyncio
async def test_sales_manager_runs():
    await run_sales_manager()
    assert True  # passes if no error occurs
