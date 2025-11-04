const fs = require('fs');
const path = require('path');

class FileHandler {
    validateFileType(mimeType) {
        const allowedTypes = {
            'image/jpeg': true,
            'image/png': true,
            'video/mp4': true,
            'audio/mpeg': true,
            'text/plain': true
        };
        return allowedTypes[mimeType] || false;
    }

    getFileExtension(filename) {
        return path.extname(filename).toLowerCase();
    }

    generateUniqueFilename(originalName) {
        const ext = this.getFileExtension(originalName);
        const timestamp = Date.now();
        const random = Math.round(Math.random() * 1E9);
        return `file-${timestamp}-${random}${ext}`;
    }

    deleteFile(filePath) {
        return new Promise((resolve, reject) => {
            if (fs.existsSync(filePath)) {
                fs.unlink(filePath, (err) => {
                    if (err) reject(err);
                    else resolve();
                });
            } else {
                resolve();
            }
        });
    }
}

module.exports = new FileHandler();