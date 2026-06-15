from datetime import datetime

ALPHABET = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"

class Xoshiro128StarStar:
    def __init__(self, seed):
        self.s = [
            seed & 0xFFFFFFFF,
            (seed * 0x9E3779B9) & 0xFFFFFFFF,
            (seed * 0x243F6A88) & 0xFFFFFFFF,
            (seed * 0xB7E15162) & 0xFFFFFFFF,
        ]

    @staticmethod
    def rotl(x, k):
        return ((x << k) | (x >> (32 - k))) & 0xFFFFFFFF

    def next(self):
        s0, s1, s2, s3 = self.s

        result = self.rotl((s1 * 5) & 0xFFFFFFFF, 7)
        result = (result * 9) & 0xFFFFFFFF

        t = (s1 << 9) & 0xFFFFFFFF

        s2 ^= s0
        s3 ^= s1
        s1 ^= s2
        s0 ^= s3

        s2 ^= t
        s3 = self.rotl(s3, 11)

        self.s = [s0, s1, s2, s3]

        return result


def recovery_code(rng):
    return (
        "".join(ALPHABET[rng.next() % len(ALPHABET)] for _ in range(4))
        + "-"
        + "".join(ALPHABET[rng.next() % len(ALPHABET)] for _ in range(4))
    )


def generate_backup_codes(count=10, seed=123456789):
    rng = Xoshiro128StarStar(seed)
    return [recovery_code(rng) for _ in range(count)]


if __name__ == "__main__":
    print("=" * 50)
    print("ACCOUNT RECOVERY CODES")
    print("=" * 50)
    print("Generated:", datetime.utcnow().isoformat() + "Z")
    print()

    for code in generate_backup_codes():
        print(code)