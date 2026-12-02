"""Send five concurrent requests and measure elapsed time."""
from concurrent.futures import ThreadPoolExecutor
from time import perf_counter
from urllib.request import urlopen


def request(number):
    start = perf_counter()
    with urlopen("http://127.0.0.1:8080/slow", timeout=15) as response:
        response.read()
        status = response.status
    return number, status, perf_counter() - start


if __name__ == "__main__":
    start = perf_counter()
    with ThreadPoolExecutor(max_workers=5) as pool:
        results = list(pool.map(request, range(1, 6)))
    for number, status, elapsed in results:
        print(f"Request {number}: HTTP {status}, {elapsed:.3f}s")
    print(f"Total: {perf_counter() - start:.3f}s")
