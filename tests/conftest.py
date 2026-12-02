import pytest
from stuff.accum import Accumulator

@pytest.fixture
def accum(scope='function'): #options: session, function, class, module, package
    yield Accumulator()
    print("DONE with the test!")

@pytest.fixture
def accum2():
    return Accumulator()