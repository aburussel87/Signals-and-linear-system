import math

class Fraction():
    def __init__(self, numerator, denominator):
        if not isinstance(numerator, int):
            raise TypeError(f'Numerator: {numerator}, must be an integer!')
        if not isinstance(denominator, int):
            raise TypeError(f'Denominator: {denominator}, must be an integer!')
        if denominator == 0:
            raise ValueError("Denominator cannot be zero!")
        self.numerator = numerator
        self.denominator = denominator
        gcd = math.gcd(self.numerator, self.denominator)
        if gcd > 1:
            self.numerator = self.numerator // gcd
            self.denominator = self.denominator // gcd
        if self.denominator < 0:
            self.numerator *= -1
            self.denominator *= -1
        self.value = self.numerator / self.denominator

    def getValue(self):
        return self.value

    def __str__(self):
        return f'{self.numerator}/{self.denominator} = {self.value}'

    def __add__(self, other):
        if not isinstance(other, Fraction):
            raise TypeError('Second value is not a fraction!')
        new_denominator = math.lcm(self.denominator, other.denominator)
        new_numerator = self.numerator * (new_denominator // self.denominator) + \
                        other.numerator * (new_denominator // other.denominator)
        return Fraction(new_numerator, new_denominator)

    def __sub__(self, other):
        if not isinstance(other, Fraction):
            raise TypeError('Second value is not a fraction!')
        new_denominator = math.lcm(self.denominator, other.denominator)
        new_numerator = self.numerator * (new_denominator // self.denominator) - \
                        other.numerator * (new_denominator // other.denominator)
        return Fraction(new_numerator, new_denominator)

    def __mul__(self, other):
        if not isinstance(other, Fraction):
            raise TypeError('Second value is not a fraction!')
        return Fraction(self.numerator * other.numerator, self.denominator * other.denominator)

    def __truediv__(self, other):
        if not isinstance(other, Fraction):
            raise TypeError('Second value is not a fraction!')
        return Fraction(self.numerator * other.denominator, self.denominator * other.numerator)

    def __eq__(self, other):
        if not isinstance(other, Fraction):
            return False
        return self.numerator == other.numerator and self.denominator == other.denominator

    def __ne__(self, other):
        return not self == other

    def __lt__(self, other):
        if not isinstance(other, Fraction):
            raise TypeError('Second value is not a fraction!')
        return self.value < other.value

    def __le__(self, other):
        if not isinstance(other, Fraction):
            raise TypeError('Second value is not a fraction!')
        return self.value <= other.value

    def __gt__(self, other):
        if not isinstance(other, Fraction):
            raise TypeError('Second value is not a fraction!')
        return self.value > other.value

    def __ge__(self, other):
        if not isinstance(other, Fraction):
            raise TypeError('Second value is not a fraction!')
        return self.value >= other.value

# ---------------- Main Function ----------------

def main():
    f1 = Fraction(2, 3)
    f2 = Fraction(4, 5)
    f3 = Fraction(2, 3)

    print("f1:", f1)
    print("f2:", f2)
    print("f3:", f3)

    print("f1 + f2 =", f1 + f2)
    print("f1 - f2 =", f1 - f2)
    print("f1 * f2 =", f1 * f2)
    print("f1 / f2 =", f1 / f2)

    print("f1 == f3:", f1 == f3)
    print("f1 != f2:", f1 != f2)
    print("f1 < f2:", f1 < f2)
    print("f1 <= f3:", f1 <= f3)
    print("f2 > f1:", f2 > f1)
    print("f2 >= f1:", f2 >= f1)

if __name__ == "__main__":
    main()
