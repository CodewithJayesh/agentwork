from flask import Blueprint, request, jsonify
from models.user import User
from functools import wraps

auth_bp = Blueprint('auth', __name__)

def token_required(f):
    """Decorator to require JWT token for protected routes"""
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        
        # Get token from header
        if 'Authorization' in request.headers:
            auth_header = request.headers['Authorization']
            try:
                token = auth_header.split(" ")[1]  # Bearer <token>
            except IndexError:
                return jsonify({'message': 'Invalid token format'}), 401
        
        if not token:
            return jsonify({'message': 'Token is missing'}), 401
        
        try:
            current_user = User.verify_token(token)
            if not current_user:
                return jsonify({'message': 'Invalid token'}), 401
        except ValueError as e:
            return jsonify({'message': str(e)}), 401
        
        return f(current_user, *args, **kwargs)
    
    return decorated

@auth_bp.route('/register', methods=['POST'])
def register():
    """Register a new user"""
    try:
        data = request.get_json()
        
        # Validate required fields
        if not data or not data.get('email') or not data.get('password'):
            return jsonify({'message': 'Email and password are required'}), 400
        
        email = data['email']
        password = data['password']
        name = data.get('name', '')
        
        # Validate email format (basic validation)
        if '@' not in email or '.' not in email:
            return jsonify({'message': 'Invalid email format'}), 400
        
        # Validate password length
        if len(password) < 6:
            return jsonify({'message': 'Password must be at least 6 characters long'}), 400
        
        # Create and save user
        user = User(email=email, password=password, name=name)
        user.save()
        
        # Generate token
        token = user.generate_token()
        
        return jsonify({
            'message': 'User registered successfully',
            'token': token,
            'user': {
                'id': str(user._id),
                'email': user.email,
                'name': user.name
            }
        }), 201
        
    except ValueError as e:
        return jsonify({'message': str(e)}), 400
    except Exception as e:
        return jsonify({'message': 'An error occurred during registration'}), 500

@auth_bp.route('/login', methods=['POST'])
def login():
    """Login user"""
    try:
        data = request.get_json()
        
        # Validate required fields
        if not data or not data.get('email') or not data.get('password'):
            return jsonify({'message': 'Email and password are required'}), 400
        
        email = data['email']
        password = data['password']
        
        # Find user by email
        user = User.find_by_email(email)
        if not user:
            return jsonify({'message': 'Invalid email or password'}), 401
        
        # Authenticate user
        if not user.authenticate(password):
            return jsonify({'message': 'Invalid email or password'}), 401
        
        # Generate token
        token = user.generate_token()
        
        return jsonify({
            'message': 'Login successful',
            'token': token,
            'user': {
                'id': str(user._id),
                'email': user.email,
                'name': user.name
            }
        }), 200
        
    except Exception as e:
        return jsonify({'message': 'An error occurred during login'}), 500

@auth_bp.route('/user', methods=['GET'])
@token_required
def get_user(current_user):
    """Get current user information"""
    return jsonify({
        'user': {
            'id': str(current_user._id),
            'email': current_user.email,
            'name': current_user.name
        }
    }), 200

@auth_bp.route('/verify', methods=['POST'])
def verify_token():
    """Verify JWT token"""
    try:
        data = request.get_json()
        
        if not data or not data.get('token'):
            return jsonify({'message': 'Token is required'}), 400
        
        token = data['token']
        user = User.verify_token(token)
        
        if user:
            return jsonify({
                'valid': True,
                'user': {
                    'id': str(user._id),
                    'email': user.email,
                    'name': user.name
                }
            }), 200
        else:
            return jsonify({'valid': False, 'message': 'Invalid token'}), 401
            
    except ValueError as e:
        return jsonify({'valid': False, 'message': str(e)}), 401
    except Exception as e:
        return jsonify({'message': 'An error occurred'}), 500
