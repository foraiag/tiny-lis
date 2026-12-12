# Readable source for the golfed Tiny LIS entry in main.py.
# Patience sorting keeps, for every subsequence length, the
# smallest tail seen so far. Searching for x - 1 with bisect
# finds the first tail that is >= x, so equal values replace
# a tail instead of extending it: the subsequence stays
# strictly increasing.
import bisect
import glob


def lis_length(values):
    tails = []
    for x in values:
        i = bisect.bisect(tails, x - 1)
        tails[i:i + 1] = [x]
    return len(tails)


def main():
    path, = glob.glob("/input/*")
    lines = open(path).read().splitlines()
    answers = [lis_length(map(int, line.split())) for line in lines[2::2]]
    with open("/output" + path[6:-2] + "out", "w") as f:
        for answer in answers:
            print(answer, file=f)


if __name__ == "__main__":
    main()
