class Solution:
    def restoreIpAddresses(self, s: str) -> list[str]:

        result = []

        def backtrack(index, path):

            if len(path) == 4:

                if index == len(s):
                    result.append(".".join(path))

                return

            for length in range(1, 4):

                if index + length > len(s):
                    break

                segment = s[index:index + length]

                if len(segment) > 1 and segment[0] == '0':
                    continue

                if int(segment) > 255:
                    continue

                path.append(segment)

                backtrack(index + length, path)

                path.pop()

        backtrack(0, [])

        return result


if __name__ == "__main__":

    obj = Solution()

    s = input("Enter a string: ")

    print(obj.restoreIpAddresses(s))
