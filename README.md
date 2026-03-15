# LAN Collaboration System

A simple web-based LAN collaboration tool for real-time chat and file sharing.

## Features

- **Real-time Chat**: Send messages in real-time using WebSockets.
- **File Upload**: Upload files via drag-and-drop or file picker.
- **File Download**: Download shared files directly from the web interface.
- **User Authentication**: Simple login system with predefined users.
- **QR Code Access**: Generate a QR code for easy access from mobile devices.

## Installation

1. Clone or download the project files.

2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Run the application:
   ```
   python app.py
   ```

4. Open your browser and go to `http://localhost:5001`.

5. Log in with one of the following credentials:
   - Username: `admin`, Password: `admin123`
   - Username: `user`, Password: `user123`

## Usage

- **Chat**: Type messages in the input box and click "Send".
- **Upload Files**: Drag and drop files into the drop zone or use the file picker and click "Upload".
- **Download Files**: Click the "Download" button next to any available file.
- **Logout**: Click the "Logout" link to log out.

## Project Structure

- `app.py`: Main Flask application with SocketIO integration.
- `config.py`: Configuration file with upload folder and user credentials.
- `generate_qr.py`: Script to generate QR code for server access.
- `requirements.txt`: Python dependencies.
- `static/`: CSS, JavaScript, and QR code image.
- `templates/`: HTML templates for the web interface.
- `uploads/`: Directory for uploaded files.

## Technologies Used

- Flask
- Flask-SocketIO
- Python
- HTML/CSS/JavaScript

## License

This project is open-source. Feel free to modify and distribute.