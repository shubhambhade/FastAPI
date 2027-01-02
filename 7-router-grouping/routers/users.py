from fastapi import APIRouter

userRouter = APIRouter()

@userRouter.get("/")
def get_users():
    return {
        "status": "success",
        "message": "All users fetched successfully"
    }


@userRouter.get("/{user_id}")
def get_user(user_id: int):
    return {
        "status": "success",
        "user_id": user_id
    }


@userRouter.post("/")
def create_user(name: str, email: str):
    return {
        "status": "success",
        "message": "User created successfully",
        "user": {
            "name": name,
            "email": email
        }
    }


@userRouter.put("/{user_id}")
def update_user(user_id: int, name: str, email: str):
    return {
        "status": "success",
        "message": "User updated successfully",
        "user_id": user_id,
        "name": name,
        "email": email
    }


@userRouter.delete("/{user_id}")
def delete_user(user_id: int):
    return {
        "status": "success",
        "message": "User deleted successfully",
        "user_id": user_id
    }