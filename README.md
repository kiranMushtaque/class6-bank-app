# FastAPI Banking Application

This is a simple banking application built with FastAPI, featuring in-memory storage for users and their balances.

## Features

-   **User Authentication**: Authenticate users with a username and password.
-   **Deposit Funds**: Deposit money into a user's account.
-   **Bank Transfer**: Transfer funds between two user accounts.

## Setup and Run

To get this project up and running, follow these steps:

1.  **Create a virtual environment** (recommended):
    ```bash
    python -m venv venv
    ```

2.  **Activate the virtual environment**:
    *   **On Windows**:
        ```bash
        .\venv\Scripts\activate
        ```
    *   **On macOS and Linux**:
        ```bash
        source venv/bin/activate
        ```

3.  **Install the required libraries**:
    ```bash
    pip install fastapi uvicorn
    ```

4.  **Run the application**:
    ```bash
    uvicorn main:app --reload
    ```
    The `--reload` flag enables auto-reloading of the server on code changes, which is useful for development.

## API Endpoints

Once the application is running, you can access the interactive API documentation (Swagger UI) at:
`http://127.0.0.1:8000/docs`

Here's a summary of the available endpoints:

### `POST /authenticate`

Authenticates a user and returns their current balance.

-   **Request Body**:
    ```json
    {
        "username": "user1",
        "password": "password1"
    }
    ```
-   **Success Response**:
    ```json
    {
        "message": "Authentication successful",
        "balance": 1000.0
    }
    ```
-   **Error Response**: `401 Unauthorized` if credentials are invalid.

### `POST /deposit`

Deposits a specified amount into a user's account.

-   **Request Body**:
    ```json
    {
        "username": "user1",
        "amount": 500.0
    }
    ```
-   **Success Response**:
    ```json
    {
        "message": "Deposit successful",
        "balance": 1500.0
    }
    ```
-   **Error Response**: `404 Not Found` if the user does not exist.

### `POST /bank-transfer`

Transfers a specified amount from one user's account to another.

-   **Request Body**:
    ```json
    {
        "from_username": "user1",
        "to_username": "user2",
        "amount": 200.0
    }
    ```
-   **Success Response**:
    ```json
    {
        "message": "Transfer successful",
        "from_user_balance": 800.0,
        "to_user_balance": 700.0
    }
    ```
-   **Error Responses**:
    -   `404 Not Found` if sender or receiver does not exist.
    -   `400 Bad Request` if the sender has insufficient funds.

## In-Memory Data

The application uses in-memory dictionaries for storing user data and balances. This means that any changes made (deposits, transfers) will be lost when the application restarts.

**Initial Users:**
- `user1`: password `password1`, balance `1000.0`
- `user2`: password `password2`, balance `500.0`
