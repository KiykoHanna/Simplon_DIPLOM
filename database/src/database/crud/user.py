from sqlalchemy import select
from sqlalchemy.orm import Session

from database.crud.base import CRUDBase
from database.models.user import User


class CRUDUser(CRUDBase[User]):
    def get_by_username(
        self,
        session: Session,
        username: str,
    ) -> User | None:
        statement = select(User).where(
            User.username == username
        )
        return session.scalar(statement)

    def get_by_email(
        self,
        session: Session,
        email: str,
    ) -> User | None:
        statement = select(User).where(
            User.email == email
        )
        return session.scalar(statement)


user = CRUDUser(User)