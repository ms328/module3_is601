# operations.py
# This file defines a class Operations that contains four simple math methods:
# addition, subtraction, multiplication, and division.


class Operations:
    """
    The Operations class provides static methods to perform basic arithmetic operations:
    addition, subtraction, multiplication, and division.
    """

    @staticmethod
    def addition(a: float, b: float) -> float:
        """
        Returns the sum of a and b.
        Example: Operations.addition(5.0, 3.0) -> 8.0
        """
        return a + b

    @staticmethod
    def subtraction(a: float, b: float) -> float:
        """
        Returns the difference of a and b (a - b).
        Example: Operations.subtraction(10.0, 4.0) -> 6.0
        """
        return a - b

    @staticmethod
    def multiplication(a: float, b: float) -> float:
        """
        Returns the product of a and b.
        Example: Operations.multiplication(2.0, 3.0) -> 6.0
        """
        return a * b

    @staticmethod
    def division(a: float, b: float) -> float:
        """
        Returns the quotient of a divided by b.
        Raises ValueError if b is zero.
        Example: Operations.division(10.0, 2.0) -> 5.0
        """
        if b == 0:
            raise ValueError("Division by zero is not allowed.")
        return a / b
