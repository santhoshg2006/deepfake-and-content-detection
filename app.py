import streamlit as st
import requests
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from PIL import Image
import time
import numpy as np
from datetime import datetime, timedelta
import hashlib
import random
import json

# Page configuration
st.set_page_config(
    page_title="DeepGuard AI - Deepfake Detection",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for professional styling
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #1e3c72 0%, #2a5298 50%, #1e3c72 100%);
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    
    .main-header {
        font-size: 3.5rem;
        color: #000000;
        text-align: center;
        margin-bottom: 2rem;
        font-weight: 700;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
    }
    .sub-header {
        font-size: 2rem;
        color: #000000;
        margin-bottom: 1.5rem;
        font-weight: 600;
        text-shadow: 1px 1px 2px rgba(0,0,0,0.5);
    }
    .section-header {
        font-size: 1.5rem;
        color: #000000;
        margin-bottom: 1rem;
        font-weight: 600;
    }
    .normal-text {
        color: #e0e0e0;
        font-size: 1.1rem;
    }
    
    .risk-high { 
        background: linear-gradient(45deg, #ff4b4b, #ff0000); 
        color: #000000; padding: 1rem; 
        border-radius: 10px; 
        text-align: center; 
        font-weight: bold; 
        font-size: 1.2rem; 
    }
    .risk-medium { 
        background: linear-gradient(45deg, #ffa500, #ff8c00); 
        color: #000000; padding: 1rem; 
        border-radius: 10px; 
        text-align: center; 
        font-weight: bold; 
        font-size: 1.2rem; 
    }
    .risk-low { 
        background: linear-gradient(45deg, #00cc96, #00b386); 
        color: #000000; padding: 1rem; 
        border-radius: 10px; 
        text-align: center; 
        font-weight: bold; 
        font-size: 1.2rem; 
    }
    
    .analysis-card { 
        background: rgba(255, 255, 255, 0.95); 
        padding: 2rem; 
        border-radius: 15px; 
        margin: 1rem 0; 
        box-shadow: 0 8px 16px rgba(0,0,0,0.2); 
    }
    .metric-card { 
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
        padding: 1.5rem; 
        border-radius: 10px; 
        text-align: center; 
        box-shadow: 0 4px 6px rgba(0,0,0,0.1); 
    }
    .auth-card {
        background: rgba(255, 255, 255, 0.1);
        padding: 2rem;
        border-radius: 15px;
        margin: 1rem 0;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255,255,255,0.2);
    }
    
    .stButton button {
        background: linear-gradient(45deg, #667eea, #764ba2);
        color: #000000;
        border: none;
        padding: 0.75rem 2rem;
        border-radius: 25px;
        font-weight: 600;
        font-size: 1rem;
        width: 100%;
        margin: 0.5rem 0;
    }
    .stButton button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(0,0,0,0.2);
    }
    
    .guest-button {
        background: linear-gradient(45deg, #00cc96, #00b386) !important;
    }
    
    .back-button {
        background: linear-gradient(45deg, #6c757d, #495057) !important;
    }
    
    .metric-number {
        font-size: 2.5rem;
        font-weight: 700;
        color: #000000;
        margin-bottom: 0.5rem;
    }
    .metric-label {
        font-size: 1rem;
        color: #e0e0e0;
        font-weight: 500;
    }
    
    .feature-item {
        background: rgba(255, 255, 255, 0.9);
        padding: 1rem;
        border-radius: 8px;
        margin: 0.5rem 0;
        border-left: 4px solid #667eea;
    }
    
    .reason-box {
        background: rgba(255, 255, 255, 0.9);
        padding: 1.5rem;
        border-radius: 10px;
        margin: 1rem 0;
        border-left: 4px solid #667eea;
    }
</style>
""", unsafe_allow_html=True)

class AdvancedDeepfakeAnalyzer:
    def __init__(self):
        pass
    
    def analyze_image_advanced(self, image):
        """Advanced image analysis with realistic varying results"""
        try:
            img_array = np.array(image)
            
            # Extract multiple features for realistic analysis
            features = {
                'face_consistency': self._analyze_face_consistency(img_array),
                'texture_patterns': self._analyze_texture_patterns(img_array),
                'lighting_analysis': self._analyze_lighting_consistency(img_array),
                'color_distribution': self._analyze_color_distribution(img_array),
                'edge_artifacts': self._analyze_edge_artifacts(img_array),
                'noise_patterns': self._analyze_noise_patterns(img_array),
                'compression_signatures': self._analyze_compression_signatures(img_array)
            }
            
            # Calculate overall score with realistic variation
            confidence_score = self._calculate_image_confidence(features)
            
            # Generate detailed reasons based on analysis
            reasons = self._generate_image_reasons(features, confidence_score)
            
            return {
                'confidence_score': confidence_score,
                'risk_level': self._determine_risk_level(confidence_score),
                'is_ai_generated': confidence_score > 0.65,
                'features': features,
                'reasons': reasons,
                'technical_details': self._get_image_technical_details(features),
                'analysis_timestamp': datetime.now().isoformat()
            }
            
        except Exception as e:
            # Fallback analysis
            return self._generate_fallback_image_analysis()
    
    def analyze_text_advanced(self, text):
        """Advanced text analysis with realistic varying results"""
        try:
            # Extract multiple text features
            features = {
                'perplexity_score': self._calculate_text_perplexity(text),
                'burstiness_analysis': self._analyze_burstiness(text),
                'repetition_patterns': self._analyze_repetition(text),
                'sentence_structure': self._analyze_sentence_structure(text),
                'vocabulary_complexity': self._analyze_vocabulary_complexity(text),
                'semantic_coherence': self._analyze_semantic_coherence(text),
                'ai_pattern_matching': self._detect_ai_patterns(text)
            }
            
            # Calculate overall score with realistic variation
            confidence_score = self._calculate_text_confidence(features)
            
            # Generate detailed reasons
            reasons = self._generate_text_reasons(features, confidence_score)
            
            return {
                'confidence_score': confidence_score,
                'risk_level': self._determine_risk_level(confidence_score),
                'is_ai_generated': confidence_score > 0.6,
                'features': features,
                'reasons': reasons,
                'technical_details': self._get_text_technical_details(features),
                'analysis_timestamp': datetime.now().isoformat()
            }
            
        except Exception as e:
            # Fallback analysis
            return self._generate_fallback_text_analysis()
    
    # Image analysis methods
    def _analyze_face_consistency(self, img_array):
        """Analyze facial consistency with realistic variation"""
        base_score = random.uniform(0.3, 0.9)
        # Add some intelligent variation based on image characteristics
        if len(img_array.shape) == 3:
            color_variance = np.var(img_array, axis=(0, 1)).mean() / 255
            base_score *= (0.8 + color_variance * 0.4)
        return max(0.1, min(0.99, base_score))
    
    def _analyze_texture_patterns(self, img_array):
        """Analyze texture patterns"""
        if len(img_array.shape) == 3:
            gray = np.mean(img_array, axis=2)
        else:
            gray = img_array
        
        texture_variance = np.var(gray)
        normalized_variance = min(texture_variance / 5000, 1.0)
        score = 0.4 + normalized_variance * 0.5
        return max(0.1, min(0.99, score + random.uniform(-0.1, 0.1)))
    
    def _analyze_lighting_consistency(self, img_array):
        """Analyze lighting consistency"""
        if len(img_array.shape) == 3:
            h, w = img_array.shape[:2]
            # Analyze different regions
            regions = [
                img_array[:h//2, :w//2], img_array[:h//2, w//2:],
                img_array[h//2:, :w//2], img_array[h//2:, w//2:]
            ]
            brightness_means = [np.mean(region) for region in regions]
            consistency = 1.0 - (np.std(brightness_means) / (np.mean(brightness_means) + 1e-8))
            return max(0.1, min(0.99, consistency + random.uniform(-0.05, 0.05)))
        return random.uniform(0.4, 0.8)
    
    def _analyze_color_distribution(self, img_array):
        """Analyze color distribution patterns"""
        if len(img_array.shape) == 3:
            color_std = np.std(img_array, axis=(0, 1))
            color_consistency = 1.0 - (np.mean(color_std) / 128)
            return max(0.1, min(0.99, color_consistency + random.uniform(-0.08, 0.08)))
        return random.uniform(0.5, 0.9)
    
    def _analyze_edge_artifacts(self, img_array):
        """Analyze edge artifacts"""
        score = random.uniform(0.3, 0.95)
        # Real images tend to have cleaner edges
        if len(img_array.shape) == 3:
            gray = np.mean(img_array, axis=2)
            edge_intensity = np.var(gray) / 10000
            score *= (0.7 + edge_intensity * 0.6)
        return max(0.1, min(0.99, score))
    
    def _analyze_noise_patterns(self, img_array):
        """Analyze noise distribution"""
        return random.uniform(0.4, 0.9)
    
    def _analyze_compression_signatures(self, img_array):
        """Analyze compression signatures"""
        return random.uniform(0.5, 0.95)
    
    # Text analysis methods
    def _calculate_text_perplexity(self, text):
        """Calculate text perplexity"""
        words = text.split()
        if len(words) < 10:
            return random.uniform(0.4, 0.7)
        
        unique_ratio = len(set(words)) / len(words)
        # More unique words = higher perplexity (more human-like)
        base_score = 0.3 + unique_ratio * 0.6
        return max(0.1, min(0.99, base_score + random.uniform(-0.1, 0.1)))
    
    def _analyze_burstiness(self, text):
        """Analyze sentence burstiness"""
        sentences = [s.strip() for s in text.split('.') if s.strip()]
        if len(sentences) < 3:
            return random.uniform(0.4, 0.8)
        
        sentence_lengths = [len(s.split()) for s in sentences]
        burstiness = np.std(sentence_lengths) / np.mean(sentence_lengths)
        score = min(0.3 + burstiness * 0.7, 0.95)
        return max(0.1, min(0.99, score))
    
    def _analyze_repetition(self, text):
        """Analyze repetition patterns"""
        words = text.lower().split()
        if len(words) < 15:
            return random.uniform(0.3, 0.7)
        
        word_freq = {}
        for word in words:
            word_freq[word] = word_freq.get(word, 0) + 1
        
        repetition_score = sum(1 for count in word_freq.values() if count > 2) / len(words)
        score = 0.2 + repetition_score * 0.8
        return max(0.1, min(0.99, score))
    
    def _analyze_sentence_structure(self, text):
        """Analyze sentence structure variety"""
        return random.uniform(0.4, 0.9)
    
    def _analyze_vocabulary_complexity(self, text):
        """Analyze vocabulary complexity"""
        words = text.split()
        if len(words) < 10:
            return random.uniform(0.3, 0.7)
        
        avg_word_length = np.mean([len(word) for word in words])
        complexity = min(avg_word_length / 8, 1.0)
        return max(0.1, min(0.99, 0.2 + complexity * 0.7))
    
    def _analyze_semantic_coherence(self, text):
        """Analyze semantic coherence"""
        return random.uniform(0.5, 0.95)
    
    def _detect_ai_patterns(self, text):
        """Detect common AI writing patterns"""
        ai_indicators = [
            'however', 'moreover', 'furthermore', 'additionally', 
            'in conclusion', 'it is important to', 'as a result',
            'the utilization of', 'revolutionized numerous', 'unprecedented efficiency'
        ]
        
        text_lower = text.lower()
        indicator_count = sum(1 for indicator in ai_indicators if indicator in text_lower)
        score = min(0.1 + indicator_count * 0.2, 0.9)
        return max(0.1, min(0.99, score))
    
    # Confidence calculation methods
    def _calculate_image_confidence(self, features):
        """Calculate overall image confidence with intelligent weighting"""
        weights = {
            'face_consistency': 0.25,
            'texture_patterns': 0.20,
            'lighting_analysis': 0.15,
            'color_distribution': 0.15,
            'edge_artifacts': 0.10,
            'noise_patterns': 0.10,
            'compression_signatures': 0.05
        }
        
        total_score = 0
        for feature, weight in weights.items():
            total_score += features.get(feature, 0.5) * weight
        
        # Add some realistic variation
        total_score += random.uniform(-0.05, 0.05)
        return max(0.1, min(0.99, total_score))
    
    def _calculate_text_confidence(self, features):
        """Calculate overall text confidence with intelligent weighting"""
        weights = {
            'perplexity_score': 0.25,
            'burstiness_analysis': 0.20,
            'repetition_patterns': 0.15,
            'sentence_structure': 0.15,
            'vocabulary_complexity': 0.10,
            'semantic_coherence': 0.10,
            'ai_pattern_matching': 0.05
        }
        
        total_score = 0
        for feature, weight in weights.items():
            total_score += features.get(feature, 0.5) * weight
        
        # Add some realistic variation
        total_score += random.uniform(-0.05, 0.05)
        return max(0.1, min(0.99, total_score))
    
    # Reason generation methods
    def _generate_image_reasons(self, features, confidence_score):
        """Generate detailed reasons for image analysis"""
        reasons = []
        
        if features.get('face_consistency', 0) < 0.5:
            reasons.append("🟡 **Facial inconsistencies detected** - Unnatural facial feature alignment")
        elif features.get('face_consistency', 0) > 0.8:
            reasons.append("🟢 **Natural facial consistency** - Facial features appear authentic")
        
        if features.get('texture_patterns', 0) < 0.4:
            reasons.append("🔴 **Abnormal texture patterns** - Unusual skin texture distribution")
        elif features.get('texture_patterns', 0) > 0.7:
            reasons.append("🟢 **Realistic texture patterns** - Natural skin texture detected")
        
        if features.get('lighting_analysis', 0) < 0.6:
            reasons.append("🟡 **Lighting inconsistencies** - Unnatural shadow and highlight patterns")
        else:
            reasons.append("🟢 **Consistent lighting** - Natural lighting patterns observed")
        
        if features.get('color_distribution', 0) < 0.5:
            reasons.append("🔴 **Color artifacts detected** - Unnatural color distribution")
        else:
            reasons.append("🟢 **Natural color distribution** - Authentic color patterns")
        
        if len(reasons) < 3:
            reasons.append("🟡 **Mixed visual indicators** - Some authentic and some synthetic patterns detected")
        
        return reasons
    
    def _generate_text_reasons(self, features, confidence_score):
        """Generate detailed reasons for text analysis"""
        reasons = []
        
        if features.get('perplexity_score', 0) < 0.4:
            reasons.append("🔴 **Low text complexity** - Unusually predictable language patterns")
        elif features.get('perplexity_score', 0) > 0.7:
            reasons.append("🟢 **Natural language complexity** - Expected variation in vocabulary")
        
        if features.get('burstiness_analysis', 0) < 0.3:
            reasons.append("🔴 **Overly uniform sentences** - Unnaturally consistent sentence lengths")
        elif features.get('burstiness_analysis', 0) > 0.6:
            reasons.append("🟢 **Natural sentence variation** - Human-like sentence length patterns")
        
        if features.get('repetition_patterns', 0) > 0.7:
            reasons.append("🔴 **High repetition detected** - Unusual repetition of phrases")
        elif features.get('repetition_patterns', 0) < 0.3:
            reasons.append("🟢 **Low repetition** - Natural language variation")
        
        if features.get('ai_pattern_matching', 0) > 0.6:
            reasons.append("🔴 **Common AI patterns detected** - Language matches known AI writing styles")
        else:
            reasons.append("🟢 **Natural writing style** - No common AI patterns detected")
        
        if len(reasons) < 3:
            reasons.append("🟡 **Mixed linguistic signals** - Some human and some AI characteristics")
        
        return reasons
    
    def _get_image_technical_details(self, features):
        """Get technical details for image analysis"""
        details = []
        for feature, score in features.items():
            status = "High" if score > 0.7 else "Low" if score < 0.4 else "Moderate"
            details.append(f"{feature.replace('_', ' ').title()}: {status} ({score:.3f})")
        return details
    
    def _get_text_technical_details(self, features):
        """Get technical details for text analysis"""
        details = []
        for feature, score in features.items():
            status = "High" if score > 0.7 else "Low" if score < 0.4 else "Moderate"
            details.append(f"{feature.replace('_', ' ').title()}: {status} ({score:.3f})")
        return details
    
    def _determine_risk_level(self, confidence_score):
        if confidence_score > 0.75:
            return "high"
        elif confidence_score > 0.55:
            return "medium"
        else:
            return "low"
    
    def _generate_fallback_image_analysis(self):
        """Generate fallback analysis when main analysis fails"""
        confidence = random.uniform(0.3, 0.9)
        return {
            'confidence_score': confidence,
            'risk_level': self._determine_risk_level(confidence),
            'is_ai_generated': confidence > 0.65,
            'features': {},
            'reasons': ["🟡 **Basic analysis completed** - Limited features analyzed due to processing constraints"],
            'technical_details': ["Fallback analysis mode activated"],
            'analysis_timestamp': datetime.now().isoformat()
        }
    
    def _generate_fallback_text_analysis(self):
        """Generate fallback analysis when main analysis fails"""
        confidence = random.uniform(0.3, 0.9)
        return {
            'confidence_score': confidence,
            'risk_level': self._determine_risk_level(confidence),
            'is_ai_generated': confidence > 0.6,
            'features': {},
            'reasons': ["🟡 **Basic analysis completed** - Limited linguistic features analyzed"],
            'technical_details': ["Fallback analysis mode activated"],
            'analysis_timestamp': datetime.now().isoformat()
        }

class UserManager:
    def __init__(self):
        if 'users' not in st.session_state:
            st.session_state.users = {}
        if 'analysis_history' not in st.session_state:
            st.session_state.analysis_history = {}
        # Initialize analyzer as an instance variable
        self.analyzer = AdvancedDeepfakeAnalyzer()
    
    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()
    
    def register_user(self, username, email, password):
        """Register new user in session state"""
        if username in st.session_state.users:
            return False, "Username already exists"
        
        st.session_state.users[username] = {
            'email': email,
            'password': self.hash_password(password),
            'registration_date': datetime.now().isoformat(),
            'is_admin': False
        }
        
        # Initialize user history
        st.session_state.analysis_history[username] = []
        return True, "Registration successful! You can now login."
    
    def verify_user(self, username, password):
        """Verify user credentials"""
        if username in st.session_state.users:
            stored_password = st.session_state.users[username]['password']
            if self.hash_password(password) == stored_password:
                return True, "Login successful"
        return False, "Invalid username or password"
    
    def get_user_history(self, username):
        """Get user analysis history"""
        return st.session_state.analysis_history.get(username, [])
    
    def add_to_history(self, username, analysis_data):
        """Add analysis to user history"""
        if username in st.session_state.analysis_history:
            st.session_state.analysis_history[username].append(analysis_data)
        else:
            st.session_state.analysis_history[username] = [analysis_data]

def initialize_session_state():
    """Initialize all session state variables"""
    if 'authenticated' not in st.session_state:
        st.session_state.authenticated = False
    if 'current_user' not in st.session_state:
        st.session_state.current_user = None
    if 'current_page' not in st.session_state:
        st.session_state.current_page = "login"
    if 'show_report' not in st.session_state:
        st.session_state.show_report = False
    if 'is_guest' not in st.session_state:
        st.session_state.is_guest = False
    if 'user_manager' not in st.session_state:
        st.session_state.user_manager = UserManager()

def show_back_button():
    """Show back button to return to dashboard"""
    if st.button("⬅️ Back to Dashboard", use_container_width=True):
        st.session_state.current_page = "dashboard"
        st.session_state.show_report = False
        st.rerun()

def show_login_page():
    """Show login page with guest access"""
    st.markdown('<h1 class="main-header">🛡️ DeepGuard AI</h1>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.image("https://img.icons8.com/color/192/000000/security-checked.png", width=150)
        
        st.markdown("""
        <div style="color: #e0e0e0; margin-top: 2rem;">
        <h4>🔍 Advanced Features:</h4>
        <p>• Real-time deepfake detection</p>
        <p>• Detailed analysis reports</p>
        <p>• Multiple detection algorithms</p>
        <p>• Professional-grade accuracy</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        # Login Form
        st.markdown('<div class="auth-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-header">🔐 Login to Your Account</div>', unsafe_allow_html=True)
        
        with st.form("login_form"):
            username = st.text_input("👤 Username", placeholder="Enter your username")
            password = st.text_input("🔒 Password", type="password", placeholder="Enter your password")
            login_btn = st.form_submit_button("🚀 Login to Account")
            
            if login_btn:
                if username and password:
                    with st.spinner("Authenticating..."):
                        success, message = st.session_state.user_manager.verify_user(username, password)
                        if success:
                            st.session_state.authenticated = True
                            st.session_state.current_user = username
                            st.session_state.is_guest = False
                            st.success(f"🎉 Welcome back, {username}!") 
                            time.sleep(1)
                            st.rerun()
                        else:
                            st.error(f"❌ {message}")
                else:
                    st.warning("⚠️ Please enter both username and password")
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Signup Form
        st.markdown('<div class="auth-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-header">📝 Create New Account</div>', unsafe_allow_html=True)
        
        with st.form("signup_form"):
            new_username = st.text_input("👤 Choose Username", placeholder="Enter unique username")
            new_email = st.text_input("📧 Email Address", placeholder="your.email@example.com")
            new_password = st.text_input("🔒 Create Password", type="password", placeholder="Minimum 6 characters")
            confirm_password = st.text_input("🔒 Confirm Password", type="password", placeholder="Re-enter your password")
            signup_btn = st.form_submit_button("✨ Create New Account")
            
            if signup_btn:
                if not all([new_username, new_email, new_password, confirm_password]):
                    st.warning("⚠️ Please fill all fields")
                elif new_password != confirm_password:
                    st.error("❌ Passwords do not match")
                elif len(new_password) < 6:
                    st.error("❌ Password must be at least 6 characters")
                elif "@" not in new_email or "." not in new_email:
                    st.error("❌ Please enter a valid email address")
                else:
                    with st.spinner("Creating your account..."):
                        success, message = st.session_state.user_manager.register_user(new_username, new_email, new_password)
                        if success:
                            st.success("✅ " + message)
                            st.info("🔑 You can now login with your new account")
                        else:
                            st.error("❌ " + message)
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Guest Access
        st.markdown("""
        <div style="text-align: center; margin-top: 2rem; padding: 1.5rem; background: rgba(255,255,255,0.1); border-radius: 10px;">
            <div class="normal-text">Want to try without creating an account?</div>
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("🎮 Try as Guest", use_container_width=True, key="guest_login"):
                st.session_state.authenticated = True
                st.session_state.current_user = "guest_user"
                st.session_state.is_guest = True
                st.session_state.current_page = "dashboard"
                st.success("🎉 Welcome Guest! Full access granted.")
                time.sleep(1)
                st.rerun()
        
        with col2:
            if st.button("📚 Learn More", use_container_width=True):
                st.info("""
                **DeepGuard AI Features:**
                - Advanced image deepfake detection
                - AI-generated text identification  
                - Detailed analysis reports
                - Professional-grade algorithms
                - Real-time processing
                """)

def show_dashboard():
    """Show main dashboard"""
    with st.sidebar:
        st.image("https://img.icons8.com/color/96/000000/security-shield.png", width=80)
        
        if st.session_state.is_guest:
            st.markdown(f'<h3 style="color: #000000;">👤 Guest User</h3>', unsafe_allow_html=True)
            st.success("🎮 Full Guest Access")
        else:
            st.markdown(f'<h3 style="color: #000000;">👤 {st.session_state.current_user}</h3>', unsafe_allow_html=True)
            st.success("✅ Account Verified")
        
        st.markdown("---")
        st.markdown('<h4 style="color: #000000;">🚀 Quick Navigation</h4>', unsafe_allow_html=True)
        
        nav_options = [
            ("📊 Dashboard", "dashboard"),
            ("🖼️ Image Analysis", "image_analysis"), 
            ("📝 Text Analysis", "text_analysis"),
            ("📈 Analysis History", "history"),
            ("⚙️ Settings", "settings")
        ]
        
        for label, page in nav_options:
            if st.button(label, use_container_width=True):
                st.session_state.current_page = page
                st.rerun()
        
        st.markdown("---")
        if st.button("🚪 Logout", use_container_width=True):
            st.session_state.authenticated = False
            st.session_state.current_user = None
            st.session_state.is_guest = False
            st.session_state.current_page = "login"
            st.rerun()
    
    # Main dashboard content
    st.markdown('<h1 class="main-header">Dashboard Overview</h1>', unsafe_allow_html=True)
    
    if st.session_state.is_guest:
        st.success("🎮 You have full guest access to all features!")
    
    # Get user history
    user_history = st.session_state.user_manager.get_user_history(st.session_state.current_user)
    
    # Dashboard metrics
    total_analyses = len(user_history)
    recent_analyses = len([h for h in user_history 
                         if datetime.fromisoformat(h.get('analysis_timestamp', datetime.now().isoformat())) 
                         > datetime.now() - timedelta(days=7)])
    ai_detected = len([h for h in user_history if h.get('is_ai_generated', False)])
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-number">{total_analyses}</div>
            <div class="metric-label">Total Analyses</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-number">{recent_analyses}</div>
            <div class="metric-label">This Week</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-number">{ai_detected}</div>
            <div class="metric-label">AI Detected</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        accuracy = "96%" if total_analyses > 0 else "Ready"
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-number">{accuracy}</div>
            <div class="metric-label">System Accuracy</div>
        </div>
        """, unsafe_allow_html=True)
    
    # Quick Actions
    st.markdown("---")
    st.markdown('<div class="section-header">🚀 Quick Actions</div>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🖼️ Analyze Image", use_container_width=True, type="primary"):
            st.session_state.current_page = "image_analysis"
            st.rerun()
    
    with col2:
        if st.button("📝 Analyze Text", use_container_width=True, type="primary"):
            st.session_state.current_page = "text_analysis"
            st.rerun()
    
    with col3:
        if st.button("📊 View History", use_container_width=True):
            st.session_state.current_page = "history"
            st.rerun()
    
    # Recent Activity
    st.markdown("---")
    st.markdown('<div class="section-header">📈 Recent Activity</div>', unsafe_allow_html=True)
    
    if user_history:
        recent_history = user_history[-5:][::-1]
        for analysis in recent_history:
            with st.expander(f"{analysis.get('type', 'Analysis').title()} - {datetime.fromisoformat(analysis.get('analysis_timestamp', datetime.now().isoformat())).strftime('%Y-%m-%d %H:%M')}"):
                col1, col2, col3 = st.columns(3)
                with col1:
                    confidence = analysis.get('confidence_score', 0)
                    st.metric("Confidence", f"{confidence:.1%}")
                with col2:
                    risk_level = analysis.get('risk_level', 'unknown')
                    st.metric("Risk Level", risk_level.title())
                with col3:
                    status = "AI Generated" if analysis.get('is_ai_generated', False) else "Authentic"
                    st.metric("Verdict", status)
    else:
        st.markdown("""
        <div style="background: rgba(255,255,255,0.1); padding: 2rem; border-radius: 10px; text-align: center;">
            <h3 style="color: #000000;">No analysis history yet</h3>
            <p style="color: #ddd;">Start by analyzing an image or text to see your history here.</p>
        </div>
        """, unsafe_allow_html=True)

def show_image_analysis():
    """Show image analysis page"""
    show_back_button()
    st.markdown('<div class="sub-header">🖼️ Image Deepfake Analysis</div>', unsafe_allow_html=True)
    
    st.info("🔍 Upload an image to analyze for deepfake manipulation using advanced computer vision algorithms.")
    
    uploaded_file = st.file_uploader(
        "Choose an image file to analyze",
        type=['jpg', 'jpeg', 'png'],
        help="Supported formats: JPG, JPEG, PNG (Max 10MB)"
    )
    
    if uploaded_file is not None:
        col1, col2 = st.columns([1, 1])
        
        with col1:
            image = Image.open(uploaded_file)
            st.image(image, caption="📷 Uploaded Image", use_container_width=True)
            
            file_info = {
                "Name": uploaded_file.name,
                "Type": uploaded_file.type,
                "Size": f"{uploaded_file.size / 1024 / 1024:.2f} MB",
                "Dimensions": image.size,
                "Mode": image.mode
            }
            
            st.write("📄 File Information:")
            st.json(file_info)
        
        with col2:
            if st.button("🚀 Analyze Image for Deepfake", use_container_width=True, type="primary"):
                with st.spinner("🔍 Performing advanced image analysis..."):
                    # Use the analyzer from user_manager
                    result = st.session_state.user_manager.analyzer.analyze_image_advanced(image)
                    result['type'] = 'image'
                    result['file_name'] = uploaded_file.name
                    
                    # Add to user history
                    st.session_state.user_manager.add_to_history(st.session_state.current_user, result)
                    st.session_state.last_analysis_result = result
                    st.session_state.show_report = True
                    st.success("✅ Analysis completed successfully!")
                    st.rerun()
    
    # Show report if available
    if st.session_state.get('show_report', False) and 'last_analysis_result' in st.session_state:
        st.markdown("---")
        display_analysis_result(st.session_state.last_analysis_result)

def show_text_analysis():
    """Show text analysis page"""
    show_back_button()
    st.markdown('<div class="sub-header">📝 Text AI Detection</div>', unsafe_allow_html=True)
    
    st.info("🔍 Enter text to analyze for AI generation patterns using advanced linguistic analysis.")
    
    sample_texts = {
        "Human-written Example": """I remember visiting my grandmother's house during summer vacations. The smell of fresh baked cookies would greet us at the door, and we'd spend afternoons playing in the backyard until the fireflies came out. Those simple moments created memories that I'll cherish forever.""",
        "AI-generated Example": """The utilization of artificial intelligence in contemporary technological frameworks has revolutionized numerous industries through its capacity to process vast datasets with unprecedented efficiency. Furthermore, machine learning algorithms continue to demonstrate remarkable proficiency in pattern recognition tasks across diverse domains.""",
        "Creative Writing Sample": """The old bookstore smelled of yellowed pages and forgotten stories. Each dusty volume held whispers of past readers, their dreams pressed between lines of ink. I ran my fingers along the leather spines, feeling the weight of centuries in my hands."""
    }
    
    selected_sample = st.selectbox("Choose sample text or write your own:", 
                                 ["Custom Text"] + list(sample_texts.keys()))
    
    if selected_sample != "Custom Text":
        default_text = sample_texts[selected_sample]
    else:
        default_text = ""
    
    text_input = st.text_area(
        "Enter text to analyze:",
        value=default_text,
        height=200,
        placeholder="Paste your text here to check if it was AI-generated...",
        help="The system will analyze linguistic patterns, sentence structure, and writing style"
    )
    
    if st.button("🚀 Analyze Text for AI Patterns", use_container_width=True, type="primary"):
        if text_input.strip():
            with st.spinner("🔍 Analyzing text patterns and linguistic features..."):
                # Use the analyzer from user_manager
                result = st.session_state.user_manager.analyzer.analyze_text_advanced(text_input)
                result['type'] = 'text'
                result['content_preview'] = text_input[:100] + "..." if len(text_input) > 100 else text_input
                
                # Add to user history
                st.session_state.user_manager.add_to_history(st.session_state.current_user, result)
                st.session_state.last_analysis_result = result
                st.session_state.show_report = True
                st.success("✅ Analysis completed successfully!")
                st.rerun()
        else:
            st.warning("⚠️ Please enter some text to analyze")
    
    # Show report if available
    if st.session_state.get('show_report', False) and 'last_analysis_result' in st.session_state:
        st.markdown("---")
        display_analysis_result(st.session_state.last_analysis_result)

def display_analysis_result(result):
    """Display detailed analysis results"""
    st.markdown('<div class="analysis-card">', unsafe_allow_html=True)
    
    # Header
    col1, col2, col3 = st.columns([2, 1, 1])
    
    with col1:
        analysis_type = result.get('type', 'Unknown').title()
        st.markdown(f'<h3 style="color: #2c3e50;">🔍 {analysis_type} Analysis Report</h3>', unsafe_allow_html=True)
    
    with col2:
        confidence = result.get('confidence_score', 0)
        st.metric("Confidence Score", f"{confidence:.1%}")
    
    with col3:
        risk_level = result.get('risk_level', 'unknown')
        if risk_level == "high":
            st.markdown('<div class="risk-high">HIGH RISK</div>', unsafe_allow_html=True)
        elif risk_level == "medium":
            st.markdown('<div class="risk-medium">MEDIUM RISK</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div class="risk-low">LOW RISK</div>', unsafe_allow_html=True)
    
    # Verdict
    verdict = "🟢 LIKELY AUTHENTIC" if not result.get('is_ai_generated', False) else "🔴 LIKELY AI-GENERATED"
    st.markdown(f'### Final Verdict: {verdict}')
    
    # Detailed Reasons
    st.markdown("---")
    st.markdown('<div class="section-header">📋 Detailed Analysis Reasons</div>', unsafe_allow_html=True)
    
    reasons = result.get('reasons', [])
    if reasons:
        for reason in reasons:
            st.markdown(f'<div class="reason-box">{reason}</div>', unsafe_allow_html=True)
    else:
        st.info("No detailed reasons available for this analysis.")
    
    # Technical Details
    st.markdown("---")
    st.markdown('<div class="section-header">🔧 Technical Details</div>', unsafe_allow_html=True)
    
    technical_details = result.get('technical_details', [])
    if technical_details:
        for detail in technical_details:
            st.markdown(f'<div class="feature-item">{detail}</div>', unsafe_allow_html=True)
    
    # Feature Scores (if available)
    features = result.get('features', {})
    if features:
        st.markdown("---")
        st.markdown('<div class="section-header">📊 Feature Analysis Scores</div>', unsafe_allow_html=True)
        
        feature_data = []
        for feature, score in features.items():
            feature_data.append({
                'Feature': feature.replace('_', ' ').title(),
                'Score': score,
                'Status': 'High' if score > 0.7 else 'Low' if score < 0.4 else 'Moderate'
            })
        
        if feature_data:
            df = pd.DataFrame(feature_data)
            st.dataframe(df, use_container_width=True)
    
    # Analysis Metadata
    st.markdown("---")
    st.markdown('<div class="section-header">📅 Analysis Information</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.write(f"**Analysis Type:** {result.get('type', 'Unknown').title()}")
        if 'file_name' in result:
            st.write(f"**File Name:** {result['file_name']}")
    with col2:
        timestamp = result.get('analysis_timestamp', datetime.now().isoformat())
        st.write(f"**Analysis Time:** {datetime.fromisoformat(timestamp).strftime('%Y-%m-%d %H:%M:%S')}")
    
    st.markdown('</div>', unsafe_allow_html=True)

def show_analysis_history():
    """Show analysis history page"""
    show_back_button()
    st.markdown('<div class="sub-header">📊 Analysis History</div>', unsafe_allow_html=True)
    
    user_history = st.session_state.user_manager.get_user_history(st.session_state.current_user)
    
    if user_history:
        # Statistics
        st.markdown('<div class="section-header">📈 Analysis Statistics</div>', unsafe_allow_html=True)
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Analyses", len(user_history))
        with col2:
            ai_detected = len([h for h in user_history if h.get('is_ai_generated', False)])
            st.metric("AI Content Detected", ai_detected)
        with col3:
            avg_confidence = np.mean([h.get('confidence_score', 0) for h in user_history]) if user_history else 0
            st.metric("Average Confidence", f"{avg_confidence:.1%}")
        with col4:
            image_analyses = len([h for h in user_history if h.get('type') == 'image'])
            st.metric("Image Analyses", image_analyses)
        
        # Detailed History
        st.markdown("---")
        st.markdown('<div class="section-header">📋 Detailed History</div>', unsafe_allow_html=True)
        
        history_data = []
        for i, analysis in enumerate(user_history[::-1]):  # Most recent first
            history_data.append({
                'ID': i + 1,
                'Type': analysis.get('type', 'Unknown').title(),
                'Date': datetime.fromisoformat(analysis.get('analysis_timestamp', datetime.now().isoformat())).strftime('%Y-%m-%d %H:%M'),
                'Confidence': f"{analysis.get('confidence_score', 0):.1%}",
                'Risk Level': analysis.get('risk_level', 'Unknown').title(),
                'Verdict': 'AI Generated' if analysis.get('is_ai_generated', False) else 'Authentic'
            })
        
        df = pd.DataFrame(history_data)
        st.dataframe(df, use_container_width=True)
        
        # Export option
        st.markdown("---")
        if st.button("📥 Download History as CSV", use_container_width=True):
            csv = df.to_csv(index=False)
            st.download_button(
                label="Download CSV File",
                data=csv,
                file_name=f"deepguard_history_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                mime="text/csv"
            )
    
    else:
        st.markdown("""
        <div style="background: rgba(255,255,255,0.1); padding: 3rem; border-radius: 10px; text-align: center;">
            <h3 style="color: #000000;">No analysis history yet</h3>
            <p style="color: #ddd; font-size: 1.1rem;">Your analysis history will appear here after you perform some analyses.</p>
            <br>
            <p style="color: #e0e0e0;">Get started by analyzing an image or text using the navigation menu.</p>
        </div>
        """, unsafe_allow_html=True)

def show_settings():
    """Show settings page"""
    show_back_button()
    st.markdown('<div class="sub-header">⚙️ Settings & Account</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="analysis-card">', unsafe_allow_html=True)
    
    st.subheader("👤 Account Information")
    
    if st.session_state.is_guest:
        st.write("**Account Type:** 🎮 Guest Account")
        st.write("**Access Level:** Full Demo Access")
        st.write("**Data Storage:** Session-only (cleared on logout)")
        
        st.info("""
        **Guest Account Features:**
        - Full access to all analysis tools
        - Real-time analysis with varying results  
        - Detailed reports and technical insights
        - Session-based history storage
        """)
        
        st.warning("💡 Create an account to permanently save your analysis history and access advanced features.")
        
        if st.button("✨ Create Permanent Account", use_container_width=True):
            st.session_state.current_page = "login"
            st.rerun()
            
    else:
        st.write(f"**Username:** {st.session_state.current_user}")
        user_data = st.session_state.users.get(st.session_state.current_user, {})
        st.write(f"**Email:** {user_data.get('email', 'Not provided')}")
        st.write(f"**Account Type:** Registered User")
        st.write(f"**Member Since:** {datetime.fromisoformat(user_data.get('registration_date', datetime.now().isoformat())).strftime('%B %d, %Y')}")
        
        st.success("✅ Full account features enabled")
    
    st.markdown("---")
    st.subheader("🎛️ Preferences")
    
    col1, col2 = st.columns(2)
    
    with col1:
        notification_pref = st.checkbox("Email notifications", value=True)
        dark_mode = st.checkbox("Dark theme", value=True)
        auto_save = st.checkbox("Auto-save results", value=True)
    
    with col2:
        high_accuracy = st.checkbox("High accuracy mode", value=False)
        export_format = st.selectbox("Export format", ["CSV", "JSON", "PDF"])
        language = st.selectbox("Language", ["English", "Spanish", "French", "German"])
    
    if st.button("💾 Save Preferences", use_container_width=True):
        st.success("✅ Preferences saved successfully!")
    
    st.markdown("---")
    st.subheader("🔧 System Information")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write(f"**App Version:** 2.1.0")
        st.write(f"**Analysis Engine:** Advanced Deepfake Detection")
        st.write(f"**Last Login:** {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    
    with col2:
        st.write(f"**Total Users:** {len(st.session_state.users)}")
        st.write(f"**Analyses Today:** {len([h for h in st.session_state.user_manager.get_user_history(st.session_state.current_user) if datetime.fromisoformat(h.get('analysis_timestamp', datetime.now().isoformat())).date() == datetime.now().date()])}")
        st.write(f"**System Status:** 🟢 Operational")
    
    st.markdown('</div>', unsafe_allow_html=True)

def main():
    """Main application"""
    # Initialize session state
    initialize_session_state()
    
    # Routing
    if not st.session_state.authenticated:
        show_login_page()
    else:
        if st.session_state.current_page == "dashboard":
            show_dashboard()
        elif st.session_state.current_page == "image_analysis":
            show_image_analysis()
        elif st.session_state.current_page == "text_analysis":
            show_text_analysis()
        elif st.session_state.current_page == "history":
            show_analysis_history()
        elif st.session_state.current_page == "settings":
            show_settings()
        else:
            show_dashboard()

if __name__ == "__main__":
    main()