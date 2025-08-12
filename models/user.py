from models.database import get_db
import bcrypt
import jwt
from datetime import datetime, timedelta
from flask import current_app
from bson import ObjectId

class User:
    def __init__(self, email, password, name=None, _id=None):
        self.email = email
        self.password = password
        self.name = name
        self._id = _id
    
    @staticmethod
    def hash_password(password):
        """Hash a password using bcrypt"""
        return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
    
    @staticmethod
    def verify_password(password, hashed_password):
        """Verify a password against its hash"""
        return bcrypt.checkpw(password.encode('utf-8'), hashed_password)
    
    def to_dict(self):
        """Convert user to dictionary"""
        return {
            'email': self.email,
            'name': self.name,
            'created_at': datetime.utcnow()
        }
    
    def save(self):
        """Save user to database"""
        db = get_db()
        user_data = self.to_dict()
        user_data['password'] = self.hash_password(self.password)
        
        # Check if user already exists
        existing_user = db.users.find_one({'email': self.email})
        if existing_user:
            raise ValueError("User with this email already exists")
        
        result = db.users.insert_one(user_data)
        self._id = result.inserted_id
        return self
    
    @staticmethod
    def find_by_email(email):
        """Find user by email"""
        db = get_db()
        user_data = db.users.find_one({'email': email})
        if user_data:
            user = User(
                email=user_data['email'],
                password='',  # Don't return password
                name=user_data.get('name'),
                _id=user_data['_id']
            )
            user._hashed_password = user_data['password']
            return user
        return None
    
    @staticmethod
    def find_by_id(user_id):
        """Find user by ID"""
        db = get_db()
        try:
            user_data = db.users.find_one({'_id': ObjectId(user_id)})
            if user_data:
                user = User(
                    email=user_data['email'],
                    password='',  # Don't return password
                    name=user_data.get('name'),
                    _id=user_data['_id']
                )
                return user
        except Exception as e:
            return None
        return None
    
    def authenticate(self, password):
        """Authenticate user with password"""
        if hasattr(self, '_hashed_password'):
            return self.verify_password(password, self._hashed_password)
        return False
    
    def generate_token(self):
        """Generate JWT token for user"""
        payload = {
            'user_id': str(self._id),
            'email': self.email,
            'exp': datetime.utcnow() + timedelta(days=1)  # Token expires in 1 day
        }
        return jwt.encode(payload, current_app.config['JWT_SECRET_KEY'], algorithm='HS256')
    
    @staticmethod
    def verify_token(token):
        """Verify JWT token and return user"""
        try:
            payload = jwt.decode(token, current_app.config['JWT_SECRET_KEY'], algorithms=['HS256'])
            user_id = payload['user_id']
            return User.find_by_id(user_id)
        except jwt.ExpiredSignatureError:
            raise ValueError("Token has expired")
        except jwt.InvalidTokenError:
            raise ValueError("Invalid token")
