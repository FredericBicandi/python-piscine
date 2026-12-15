import sys
from starting.ex06.ft_filter import ft_filter


def main():
    try:
        assert len(sys.argv) == 3, "the arguments are bad"
        s = sys.argv[1]

        try:
            n = int(sys.argv[2])
        except ValueError:
            raise AssertionError("the arguments are bad")

        words = []
        for w in s.split(" "):
            if w:
                words.append(w)
        print(list(ft_filter(lambda w: len(w) > n, words)))
    except AssertionError as e:
        print(f"AssertionError: {e}")


if __name__ == "__main__":
    main()
