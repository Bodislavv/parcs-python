from Pyro4 import expose
import hashlib


class Solver:
    def __init__(self, workers=None, input_file_name=None, output_file_name=None):
        self.input_file_name = input_file_name
        self.output_file_name = output_file_name
        self.workers = workers

    def solve(self):
        # Read target, length, charset
        target, length, charset = self.read_input()

        # Run sequential brute-force on this node
        result = self.mymap(target, charset, length)

        # Write result
        self.write_output(result)

    @staticmethod
    @expose
    def mymap(target, charset, length):
        """
        Sequential brute-force: iterate all combinations of fixed length over charset,
        compute MD5 and compare to target. Return password when found, else None.
        """
        base = len(charset)
        total = base ** length

        # Pre-allocate list for candidate characters
        chars = ['a'] * length
        get_char = charset.__getitem__
        join_str = ''.join
        md5_func = hashlib.md5

        for idx in xrange(total):
            tmp = idx
            for pos in xrange(length - 1, -1, -1):
                chars[pos] = get_char(tmp % base)
                tmp //= base

            candidate = join_str(chars)
            if md5_func(candidate).hexdigest() == target:
                return candidate

        return None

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

