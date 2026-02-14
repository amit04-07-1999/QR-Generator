# Smart QR Generator

A modern, serverless QR Code Generator web application built with Python (FastAPI) and Vanilla JavaScript. Features a beautiful Glassmorphism UI and Vercel deployment compatibility.

## Features

-   **Dynamic QR Generation**: Generate QR codes for links, text, or locations.
-   **Customization**: Adjust QR code color, background color, and size.
-   **Modern UI**: Glassmorphism design with dark mode aesthetics.
-   **Download & Copy**: Easily download the QR code or copy it to the clipboard.
-   **Serverless**: Powered by Vercel Serverless Functions (Python).

## Tech Stack

-   **Backend**: Python, FastAPI, Pillow, qrcode
-   **Frontend**: HTML5, TailwindCSS, Vanilla JavaScript
-   **Deployment**: Vercel

## Local Development

1.  **Clone the repository** (if applicable) or navigate to the project directory.

2.  **Install Python dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the backend**:
    ```bash
    uvicorn api.index:app --reload
    ```
    The API will be available at `http://127.0.0.1:8000`.

4.  **Serve the frontend**:
    You can simply open `public/index.html` in your browser.
    *Note: For the fetch API to work with the local backend, you might need to adjust the `API_URL` in `public/index.html` to `http://127.0.0.1:8000/api/generate` if not serving via a proxy.*

## Deployment on Vercel

1.  **Install Vercel CLI** (optional, if deploying from CLI):
    ```bash
    npm i -g vercel
    ```

2.  **Deploy**:
    Run the following command in the project root:
    ```bash
    vercel
    ```
    Follow the prompts. Vercel will automatically detect the `vercel.json` configuration.

3.  **Manual Deployment (Git)**:
    -   Push the code to a GitHub repository.
    -   Import the project into Vercel.
    -   Vercel will detect the configuration and deploy it.

## Configuration

-   `vercel.json`: Configures the Python runtime for `/api` and static file serving.
-   `requirements.txt`: Lists backend dependencies.

## License

This project is open source.
