import pytest
import tempfile
import os
from unittest.mock import Mock, patch
import sqlite3
from flask import Flask


@pytest.fixture
def temp_dir():
    """Create a temporary directory for testing."""
    with tempfile.TemporaryDirectory() as tmpdir:
        yield tmpdir


@pytest.fixture
def temp_file():
    """Create a temporary file for testing."""
    with tempfile.NamedTemporaryFile(delete=False) as tmpfile:
        tmpfile_path = tmpfile.name
    yield tmpfile_path
    if os.path.exists(tmpfile_path):
        os.unlink(tmpfile_path)


@pytest.fixture
def mock_database():
    """Create a mock database connection for testing."""
    conn = Mock()
    cursor = Mock()
    conn.cursor.return_value = cursor
    return conn, cursor


@pytest.fixture
def test_app():
    """Create a test Flask application instance."""
    app = Flask(__name__)
    app.config['TESTING'] = True
    app.config['SECRET_KEY'] = 'test-secret-key'
    return app


@pytest.fixture
def client(test_app):
    """Create a test client for the Flask app."""
    return test_app.test_client()


@pytest.fixture
def app_context(test_app):
    """Create an application context for testing."""
    with test_app.app_context():
        yield test_app


@pytest.fixture
def request_context(test_app):
    """Create a request context for testing."""
    with test_app.test_request_context():
        yield


@pytest.fixture
def sample_movie_data():
    """Sample movie data for testing."""
    return [
        (1, "The Shawshank Redemption", "1994", 9.3, "Drama"),
        (2, "The Godfather", "1972", 9.2, "Crime"),
        (3, "The Dark Knight", "2008", 9.0, "Action"),
        (4, "Pulp Fiction", "1994", 8.9, "Crime"),
        (5, "Forrest Gump", "1994", 8.8, "Drama")
    ]


@pytest.fixture
def mock_sqlite_connection():
    """Mock sqlite3 connection for testing database operations."""
    with patch('sqlite3.connect') as mock_connect:
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_connect.return_value = mock_conn
        mock_conn.cursor.return_value = mock_cursor
        yield mock_conn, mock_cursor


@pytest.fixture
def mock_requests():
    """Mock requests library for testing HTTP operations."""
    with patch('requests.get') as mock_get:
        mock_response = Mock()
        mock_get.return_value = mock_response
        yield mock_response


@pytest.fixture
def sample_config():
    """Sample configuration for testing."""
    return {
        'DEBUG': False,
        'TESTING': True,
        'SECRET_KEY': 'test-key',
        'DATABASE_URL': ':memory:'
    }


@pytest.fixture(scope="session")
def test_database():
    """Create a test database for integration tests."""
    db_path = tempfile.mktemp(suffix='.db')
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Create test table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS movie250 (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            year TEXT,
            score REAL,
            genre TEXT
        )
    ''')
    
    # Insert test data
    test_data = [
        (1, "Test Movie 1", "2020", 8.5, "Drama"),
        (2, "Test Movie 2", "2021", 7.8, "Action"),
        (3, "Test Movie 3", "2022", 9.1, "Comedy")
    ]
    
    cursor.executemany(
        'INSERT INTO movie250 (id, name, year, score, genre) VALUES (?, ?, ?, ?, ?)',
        test_data
    )
    
    conn.commit()
    conn.close()
    
    yield db_path
    
    # Cleanup
    if os.path.exists(db_path):
        os.unlink(db_path)


@pytest.fixture
def mock_wordcloud():
    """Mock wordcloud functionality for testing."""
    with patch('wordcloud.WordCloud') as mock_wc:
        mock_instance = Mock()
        mock_wc.return_value = mock_instance
        mock_instance.generate.return_value = mock_instance
        yield mock_instance


@pytest.fixture
def mock_matplotlib():
    """Mock matplotlib for testing plotting functionality."""
    with patch('matplotlib.pyplot') as mock_plt:
        yield mock_plt