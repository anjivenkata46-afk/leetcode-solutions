class Solution:
    def lengthLongestPath(self, input: str) -> int:
        path_len: dict[int, int] = {}
        best = 0

        for line in input.split("\n"):
            depth = line.count("\t")
            name = line[depth:]

            if depth == 0:
                current_len = len(name)
            else:
                current_len = path_len[depth - 1] + 1 + len(name)

            path_len[depth] = current_len

            if "." in name:
                best = max(best, current_len)

        return best