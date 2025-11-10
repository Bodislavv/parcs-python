from Pyro4 import expose
import hashlib
import time

class Solver:
    def __init__(self, workers=None, input_file_name=None, output_file_name=None):
        self.input_file_name = input_file_name
        self.output_file_name = output_file_name
        self.workers = workers

    def solve(self):
        # Read input
        target, length, charset = self.read_input()
        base = len(charset)
        total = base ** length
        step = total // len(self.workers)

        # Map: Distribute chunks to workers
        mapped = []
        for i in xrange(len(self.workers)):
            start = i * step
            end = start + step if i < len(self.workers) - 1 else total
            mapped.append(self.workers[i].search_chunk(target, start, end, charset, length))

        # Reduce: return first successful result
        found = self.myreduce(mapped)
        self.write_output(found)

    @staticmethod
    @expose
    def search_chunk(target, start, end, charset, length):
        base = len(charset)
        for idx in xrange(start, end):
            candidate = ''
            temp = idx
            for _ in xrange(length):
                candidate = charset[temp % base] + candidate
                temp /= base
            if hashlib.md5(candidate).hexdigest() == target:
                return candidate
        return None

    @staticmethod
    @expose
    def myreduce(mapped):
        # Prefer non-blocking check if available; fall back to blocking .value
        while True:
            all_done = True
            for res in mapped:
                if hasattr(res, 'ready'):
                    if res.ready:
                        try:
                            result = res.value
                            if result is not None:
                                return result
                        except:
                            all_done = False
                    else:
                        all_done = False
                else:
                    # No ready attribute; blocking access
                    try:
                        result = res.value if hasattr(res, 'value') else res
                        if result is not None:
                            return result
                    except:
                        all_done = False
            if all_done:
                return None
            time.sleep(0.01)

    def read_input(self):
        f = open(self.input_file_name, 'r')
        target = f.readline().strip()
        length = int(f.readline().strip())
        charset = f.readline().strip()
        f.close()
        return target, length, charset

    def write_output(self, output):
        f = open(self.output_file_name, 'w')
        f.write(str(output) + '\n')
        f.close()