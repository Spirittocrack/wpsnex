# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
import pytest
from candles import CANDLE_SETS, load_candles


@pytest.fixture(params=CANDLE_SETS)
def candles(request):
    return load_candles(request.param)
