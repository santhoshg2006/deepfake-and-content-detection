require('dotenv').config();
const express = require('express');
const cors = require('cors');
const helmet = require('helmet');
const rateLimit = require('express-rate-limit');
const path = require('path');
const fs = require('fs');

// Import routes
const uploadRoutes = require('./uploadRoutes');
const analysisRoutes = require('./analysisRoutes');
const adminRoutes = require('./adminRoutes');

// Import database and auth
const db = require('./database');
const { auth } = require('./auth');

const app = express();
const PORT = process.env.PORT || 5000;

// Create uploads directory structure
const uploadDirs = [
    './uploads', 
    './uploads/images', 
    './uploads/videos', 
    './uploads/audio', 
    './uploads/temp',
    './uploads/text'
];

uploadDirs.forEach(dir => {
    if (!fs.existsSync(dir)) {
        fs.mkdirSync(dir, { recursive: true });
        console.log(`📁 Created directory: ${dir}`);
    }
});

// Security middleware
app.use(helmet({
    crossOriginResourcePolicy: { policy: "cross-origin" }
}));

// Rate limiting
const limiter = rateLimit({
    windowMs: 15 * 60 * 1000, // 15 minutes
    max: 100, // limit each IP to 100 requests per windowMs
    message: {
        error: 'Too many requests',
        message: 'Please try again later.'
    }
});
app.use(limiter);

// CORS configuration
app.use(cors({
    origin: process.env.FRONTEND_URL || "http://localhost:8501",
    credentials: true,
    methods: ['GET', 'POST', 'PUT', 'DELETE', 'OPTIONS'],
    allowedHeaders: ['Content-Type', 'Authorization', 'X-Requested-With']
}));

// Body parsing with increased limits for file uploads
app.use(express.json({ limit: '50mb' }));
app.use(express.urlencoded({ extended: true, limit: '50mb' }));

// Static files
app.use('/uploads', express.static('uploads'));

// API Routes
app.use('/api/upload', uploadRoutes);
app.use('/api/analyze', analysisRoutes);
app.use('/api/admin', adminRoutes);

// Auth routes
app.post('/api/auth/register', async (req, res) => {
    try {
        const { username, email, password, userType = 'general' } = req.body;
        const result = await auth.registerUser(username, email, password, userType);
        res.json(result);
    } catch (error) {
        res.status(400).json({ error: error.message });
    }
});

app.post('/api/auth/login', async (req, res) => {
    try {
        const { username, password } = req.body;
        const result = await auth.loginUser(username, password);
        res.json(result);
    } catch (error) {
        res.status(401).json({ error: error.message });
    }
});

// Health check with API status
app.get('/api/health', async (req, res) => {
    try {
        // Check database connection
        db.get("SELECT 1", (err) => {
            const dbStatus = err ? 'disconnected' : 'connected';
            
            res.json({ 
                status: 'OK', 
                timestamp: new Date().toISOString(),
                environment: process.env.NODE_ENV || 'development',
                database: dbStatus,
                services: {
                    openai: process.env.OPENAI_API_KEY ? 'configured' : 'missing',
                    hive: process.env.HIVE_API_KEY ? 'configured' : 'missing'
                }
            });
        });
    } catch (error) {
        res.status(500).json({ 
            status: 'ERROR', 
            error: error.message 
        });
    }
});

// API documentation
app.get('/api', (req, res) => {
    res.json({
        name: 'Deepfake Authenticity Monitor API',
        version: '1.0.0',
        endpoints: {
            auth: {
                register: 'POST /api/auth/register',
                login: 'POST /api/auth/login'
            },
            upload: {
                image: 'POST /api/upload/image',
                video: 'POST /api/upload/video',
                audio: 'POST /api/upload/audio'
            },
            analyze: {
                text: 'POST /api/analyze/text'
            },
            admin: {
                scans: 'GET /api/admin/scans',
                stats: 'GET /api/admin/stats'
            }
        }
    });
});

// Error handling middleware
app.use((err, req, res, next) => {
    console.error('🚨 Error:', err.stack);
    
    if (err.code === 'LIMIT_FILE_SIZE') {
        return res.status(413).json({ 
            error: 'File too large',
            message: 'The uploaded file exceeds the maximum allowed size.',
            maxSize: process.env.MAX_FILE_SIZE || '100MB'
        });
    }
    
    res.status(500).json({ 
        error: 'Internal server error',
        message: process.env.NODE_ENV === 'development' ? err.message : 'Something went wrong!',
        ...(process.env.NODE_ENV === 'development' && { stack: err.stack })
    });
});

// 404 handler
app.use('*', (req, res) => {
    res.status(404).json({ 
        error: 'Endpoint not found',
        message: `The requested endpoint ${req.originalUrl} does not exist.`
    });
});

// Graceful shutdown
process.on('SIGTERM', () => {
    console.log('🔄 Received SIGTERM, shutting down gracefully');
    process.exit(0);
});

process.on('SIGINT', () => {
    console.log('🔄 Received SIGINT, shutting down gracefully');
    process.exit(0);
});

// Start server
app.listen(PORT, () => {
    console.log(`🚀 Backend server running on port ${PORT}`);
    console.log(`📊 Environment: ${process.env.NODE_ENV || 'development'}`);
    console.log(`🔗 API Base URL: http://localhost:${PORT}/api`);
    console.log(`❤️  Health check: http://localhost:${PORT}/api/health`);
    console.log(`📚 API Docs: http://localhost:${PORT}/api`);
});