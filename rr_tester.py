import time
import requests

ITERATIONS = 10000

TCP_IP = 'localhost'
TCP_PORT = 8036
BUFFER_SIZE = 2 ** 14

results = []
for i in range(ITERATIONS):
    start = time.time()
    r = requests.get("http://127.0.0.1:15389", timeout=100)
    end = time.time()
    result = end - start
    print('Request {}/{}: {}s'.format(i + 1, ITERATIONS, result))
    results.append(result)

results.sort()
print('\nStats:')
print('* Iterations: {}'.format(ITERATIONS))
print('* Min: {}'.format(results[0]))
print('* Max: {}'.format(results[len(results) - 1]))
print('* Average: {}'.format(sum(results)/len(results)))
h = len(results) // 2
med = results[h]
if len(results) % 2 == 0:
    med = (results[h - 1] + results[h]) / 2
print('* Median: {}'.format(med))
