const multer = require('multer');
const path = require('path');
const fs = require('fs');

// Configure storage with organized directory structure
const storage = multer.diskStorage({
    destination: (req, file, cb) => {
        let uploadPath = 'uploads';
        
        // Create organized directory structure
        const subdirectories = {
            'image': 'images',
            'video': 'videos', 
            'audio': 'audio',
            'text': 'text',
            'temp': 'temp'
        };

        let subdir = 'temp';
        
        if (file.mimetype.startsWith('image/')) {
            subdir = 'images';
        } else if (file.mimetype.startsWith('video/')) {
            subdir = 'videos';
        } else if (file.mimetype.startsWith('audio/')) {
            subdir = 'audio';
        } else if (file.mimetype.startsWith('text/')) {
            subdir = 'text';
        }

        uploadPath = path.join('uploads', subdir);
        
        // Create directory if it doesn't exist
        if (!fs.existsSync(uploadPath)) {
            fs.mkdirSync(uploadPath, { recursive: true });
        }
        
        cb(null, uploadPath);
    },
    filename: (req, file, cb) => {
        // Generate unique filename with timestamp and random string
        const timestamp = Date.now();
        const randomString = Math.random().toString(36).substring(2, 15);
        const originalName = file.originalname;
        const extension = path.extname(originalName);
        const baseName = path.basename(originalName, extension);
        
        // Sanitize filename
        const sanitizedBaseName = baseName.replace(/[^a-zA-Z0-9_-]/g, '_');
        const finalFilename = `${sanitizedBaseName}_${timestamp}_${randomString}${extension}`;
        
        cb(null, finalFilename);
    }
});

// Comprehensive file filter
const fileFilter = (req, file, cb) => {
    const allowedTypes = {
        'image/jpeg': { extensions: ['.jpg', '.jpeg'], maxSize: 50 * 1024 * 1024 }, // 50MB
        'image/png': { extensions: ['.png'], maxSize: 50 * 1024 * 1024 }, // 50MB
        'video/mp4': { extensions: ['.mp4'], maxSize: 100 * 1024 * 1024 }, // 100MB
        'audio/mpeg': { extensions: ['.mp3'], maxSize: 25 * 1024 * 1024 }, // 25MB
        'audio/wav': { extensions: ['.wav'], maxSize: 50 * 1024 * 1024 }, // 50MB
        'audio/m4a': { extensions: ['.m4a'], maxSize: 25 * 1024 * 1024 }, // 25MB
        'text/plain': { extensions: ['.txt'], maxSize: 5 * 1024 * 1024 } // 5MB
    };
    
    const fileConfig = allowedTypes[file.mimetype];
    
    if (!fileConfig) {
        const supportedTypes = Object.keys(allowedTypes).join(', ');
        return cb(new Error(`Unsupported file type: ${file.mimetype}. Supported types: ${supportedTypes}`), false);
    }
    
    // Check file extension
    const fileExtension = path.extname(file.originalname).toLowerCase();
    if (!fileConfig.extensions.includes(fileExtension)) {
        return cb(new Error(`Invalid file extension for ${file.mimetype}. Allowed: ${fileConfig.extensions.join(', ')}`), false);
    }
    
    cb(null, true);
};

// Create multer instance with comprehensive configuration
const upload = multer({
    storage: storage,
    limits: {
        fileSize: parseInt(process.env.MAX_FILE_SIZE) || 100 * 1024 * 1024, // 100MB default
        files: 1, // Maximum 1 file per upload
        fields: 10 // Maximum 10 non-file fields
    },
    fileFilter: fileFilter
});

// Enhanced error handling middleware
const handleUploadErrors = (err, req, res, next) => {
    if (err instanceof multer.MulterError) {
        switch (err.code) {
            case 'LIMIT_FILE_SIZE':
                return res.status(400).json({ 
                    error: 'File too large',
                    message: 'The uploaded file exceeds the maximum allowed size.',
                    maxSize: process.env.MAX_FILE_SIZE || '100MB'
                });
                
            case 'LIMIT_FILE_COUNT':
                return res.status(400).json({ 
                    error: 'Too many files',
                    message: 'You can only upload one file at a time.'
                });
                
            case 'LIMIT_UNEXPECTED_FILE':
                return res.status(400).json({ 
                    error: 'Unexpected field',
                    message: 'Unexpected file field in the request.'
                });
                
            case 'LIMIT_PART_COUNT':
                return res.status(400).json({ 
                    error: 'Too many parts',
                    message: 'Too many form parts in the request.'
                });
                
            default:
                return res.status(400).json({ 
                    error: 'Upload error',
                    message: err.message
                });
        }
    } else if (err) {
        // Custom validation errors
        return res.status(400).json({ 
            error: 'Validation error',
            message: err.message
        });
    }
    
    next();
};

// File validation middleware
const validateUpload = (req, res, next) => {
    if (!req.file) {
        return res.status(400).json({ 
            error: 'No file uploaded',
            message: 'Please select a file to upload.'
        });
    }
    
    // Additional validation based on file type
    const file = req.file;
    
    // Check if file was actually written
    if (!fs.existsSync(file.path)) {
        return res.status(500).json({ 
            error: 'File storage failed',
            message: 'The uploaded file could not be saved.'
        });
    }
    
    // Log successful upload
    console.log(`File uploaded: ${file.originalname} -> ${file.path} (${file.size} bytes)`);
    
    next();
};

// Utility functions
const fileUtils = {
    getFileType(mimetype) {
        if (mimetype.startsWith('image/')) return 'image';
        if (mimetype.startsWith('video/')) return 'video';
        if (mimetype.startsWith('audio/')) return 'audio';
        if (mimetype.startsWith('text/')) return 'text';
        return 'unknown';
    },
    
    formatFileSize(bytes) {
        if (bytes === 0) return '0 Bytes';
        const k = 1024;
        const sizes = ['Bytes', 'KB', 'MB', 'GB'];
        const i = Math.floor(Math.log(bytes) / Math.log(k));
        return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
    },
    
    sanitizeFilename(filename) {
        return filename.replace(/[^a-zA-Z0-9._-]/g, '_');
    },
    
    async cleanupFile(filePath) {
        try {
            if (fs.existsSync(filePath)) {
                await fs.promises.unlink(filePath);
                console.log(`Cleaned up file: ${filePath}`);
            }
        } catch (error) {
            console.error('Error cleaning up file:', error);
        }
    },
    
    getSupportedFormats() {
        return {
            images: ['JPEG', 'PNG'],
            videos: ['MP4'],
            audio: ['MP3', 'WAV', 'M4A'],
            text: ['TXT']
        };
    }
};

// Export everything
module.exports = {
    upload,
    handleUploadErrors,
    validateUpload,
    fileUtils
};