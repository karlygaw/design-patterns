'''Damir  RPO2-23K'''

#1

from dataclasses import dataclass

@dataclass(frozen=True)
class UserProfile:
    name: str
    email: str
    role: str

    def with_changes(self, name=None, email=None, role=None) -> "UserProfile":
        return UserProfile(
            name=name if name is not None else self.name,
            email=email if email is not None else self.email,
            role=role if role is not None else self.role
        )


if __name__ == "__main__":
    user1 = UserProfile("Aigerim", "aigerim@example.com", "student")
    print("Бастапқы объект:", user1)

   
    user2 = user1.with_changes(role="teacher")
    print("Жаңа объект:", user2)

 
    print("Бастапқы объект сол күйінде:", user1)


#2

from dataclasses import dataclass
from math import hypot

@dataclass(frozen=True)
class Vector2D:
    x: float
    y: float

    def add(self, other: "Vector2D") -> "Vector2D":
        """Екі вектордың қосындысын қайтарады (жаңа объект)."""
        return Vector2D(self.x + other.x, self.y + other.y)

    def scale(self, k: float) -> "Vector2D":
        """Векторды скалярға көбейтіп, жаңа объект қайтарады."""
        return Vector2D(self.x * k, self.y * k)

    
    def length(self) -> float:
        """Вектор ұзындығы."""
        return hypot(self.x, self.y)


# 3


from dataclasses import dataclass

@dataclass(frozen=True)
class FrozenInvoice:
    price: float
    quantity: int

    @property
    def total(self) -> float:
        return self.price * self.quantity

  
if __name__ == "__main__":
    invoice = FrozenInvoice(price=1200.0, quantity=3)
    print("Баға:", invoice.price)
    print("Саны:", invoice.quantity)
    print("Жалпы сома:", invoice.total)
