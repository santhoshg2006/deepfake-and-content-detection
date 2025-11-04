const jwt = require('jsonwebtoken');
const bcrypt = require('bcryptjs');

class Auth {
    constructor() {
        this.jwtSecret = process.env.JWT_SECRET || 'your-secret-key';
    }

    // Add this missing function
    generateToken(userId, userType) {
        const payload = {
            userId: userId,
            userType: userType,
            timestamp: Date.now()
        };
        return jwt.sign(payload, this.jwtSecret, { expiresIn: '24h' });
    }

    async login(username, password) {
        return new Promise((resolve, reject) => {
            db.get(
                "SELECT * FROM users WHERE username = ?", 
                [username], 
                async (err, row) => {
                    if (err) {
                        reject(err);
                        return;
                    }
                    
                    if (!row) {
                        reject(new Error("User not found"));
                        return;
                    }
                    
                    const isValid = await bcrypt.compare(password, row.password);
                    if (!isValid) {
                        reject(new Error("Invalid password"));
                        return;
                    }
                    
                    // Use the generateToken function
                    const token = this.generateToken(row.id, row.user_type);
                    resolve({
                        token: token,
                        user: {
                            id: row.id,
                            username: row.username,
                            email: row.email,
                            user_type: row.user_type
                        }
                    });
                }
            );
        });
    }

    // ... rest of your auth methods
}

module.exports = Auth;