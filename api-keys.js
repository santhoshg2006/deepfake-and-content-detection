const apiKeys = {
    // OpenAI API Configuration
    openai: {
        apiKey: process.env.OPENAI_API_KEY || '',
        baseURL: 'https://api.openai.com/v1',
        models: {
            textAnalysis: 'gpt-4', // or 'gpt-3.5-turbo'
            explanation: 'gpt-4'
        },
        endpoints: {
            chat: '/chat/completions',
            moderation: '/moderations'
        },
        limits: {
            maxTokens: 1000,
            timeout: 30000
        }
    },

    // Hive AI API Configuration
    hive: {
        apiKey: process.env.HIVE_API_KEY || '',
        baseURL: 'https://api.thehive.ai/api/v1',
        endpoints: {
            imageAnalysis: '/task',
            videoAnalysis: '/task',
            audioAnalysis: '/task'
        },
        models: {
            deepfakeDetection: 'deepfake_detection_v2',
            contentModeration: 'content_moderation'
        },
        limits: {
            timeout: 45000,
            maxRetries: 3
        }
    },

    // Optional: Alternative APIs for fallback
    alternativeAPIs: {
        // Microsoft Azure Face API (optional)
        azure: {
            endpoint: process.env.AZURE_FACE_ENDPOINT || '',
            subscriptionKey: process.env.AZURE_FACE_KEY || ''
        },
        
        // Google Vision API (optional)
        google: {
            apiKey: process.env.GOOGLE_VISION_KEY || '',
            endpoints: {
                safeSearch: '/v1/images:annotate'
            }
        },
        
        // Amazon Rekognition (optional)
        aws: {
            accessKeyId: process.env.AWS_ACCESS_KEY_ID || '',
            secretAccessKey: process.env.AWS_SECRET_ACCESS_KEY || '',
            region: process.env.AWS_REGION || 'us-east-1'
        }
    }
};

// Validation function to check if required API keys are present
function validateAPIKeys() {
    const errors = [];
    
    if (!apiKeys.openai.apiKey) {
        errors.push('OPENAI_API_KEY is required for text analysis');
    }
    
    if (!apiKeys.hive.apiKey) {
        errors.push('HIVE_API_KEY is required for image/video/audio analysis');
    }
    
    // Check if API keys are in placeholder format
    const placeholderRegex = /your_.*_key_here|changeme|placeholder/i;
    
    if (placeholderRegex.test(apiKeys.openai.apiKey)) {
        errors.push('OPENAI_API_KEY appears to be a placeholder. Please set a real API key.');
    }
    
    if (placeholderRegex.test(apiKeys.hive.apiKey)) {
        errors.push('HIVE_API_KEY appears to be a placeholder. Please set a real API key.');
    }
    
    return errors;
}

// Function to mask API keys for logging (security)
function maskAPIKey(apiKey) {
    if (!apiKey || apiKey.length < 8) {
        return '***';
    }
    return apiKey.substring(0, 4) + '***' + apiKey.substring(apiKey.length - 4);
}

// API Key rotation and management
class KeyManager {
    constructor() {
        this.availableKeys = {
            openai: [apiKeys.openai.apiKey],
            hive: [apiKeys.hive.apiKey]
        };
        this.currentIndex = {
            openai: 0,
            hive: 0
        };
        this.failedKeys = new Set();
    }

    getKey(service) {
        if (!this.availableKeys[service] || this.availableKeys[service].length === 0) {
            throw new Error(`No API keys available for ${service}`);
        }
        
        const key = this.availableKeys[service][this.currentIndex[service]];
        
        // Rotate to next key for next request
        this.currentIndex[service] = (this.currentIndex[service] + 1) % this.availableKeys[service].length;
        
        return key;
    }

    markKeyAsFailed(service, key) {
        this.failedKeys.add(`${service}:${key}`);
        console.warn(`Marked ${service} key as failed: ${maskAPIKey(key)}`);
    }

    addKey(service, key) {
        if (!this.availableKeys[service]) {
            this.availableKeys[service] = [];
        }
        this.availableKeys[service].push(key);
    }

    getKeyStatus() {
        const status = {};
        
        Object.keys(this.availableKeys).forEach(service => {
            status[service] = {
                total: this.availableKeys[service].length,
                active: this.availableKeys[service].length - Array.from(this.failedKeys).filter(k => k.startsWith(service)).length,
                currentIndex: this.currentIndex[service]
            };
        });
        
        return status;
    }
}

// Rate limiting configuration per API
const rateLimits = {
    openai: {
        requestsPerMinute: 60,
        requestsPerDay: 1000,
        costPerRequest: 0.002 // approximate cost in USD
    },
    hive: {
        requestsPerMinute: 30,
        requestsPerDay: 500,
        costPerRequest: 0.005 // approximate cost in USD
    }
};

// API Usage tracking
class UsageTracker {
    constructor() {
        this.usage = {
            openai: {
                today: 0,
                month: 0,
                totalCost: 0
            },
            hive: {
                today: 0,
                month: 0,
                totalCost: 0
            }
        };
        this.lastReset = new Date();
    }

    trackUsage(service, count = 1) {
        if (!this.usage[service]) {
            this.usage[service] = { today: 0, month: 0, totalCost: 0 };
        }
        
        this.usage[service].today += count;
        this.usage[service].month += count;
        this.usage[service].totalCost += count * rateLimits[service]?.costPerRequest || 0;
        
        this.checkAndReset();
    }

    checkAndReset() {
        const now = new Date();
        const today = new Date().toDateString();
        const lastResetDay = this.lastReset.toDateString();
        
        if (today !== lastResetDay) {
            // Reset daily counters
            Object.keys(this.usage).forEach(service => {
                this.usage[service].today = 0;
            });
            this.lastReset = now;
        }
        
        // Reset monthly counters on first day of month
        if (now.getDate() === 1 && this.lastReset.getDate() !== 1) {
            Object.keys(this.usage).forEach(service => {
                this.usage[service].month = 0;
            });
        }
    }

    getUsage(service = null) {
        if (service) {
            return this.usage[service] || null;
        }
        return this.usage;
    }

    getEstimatedCost() {
        let total = 0;
        Object.keys(this.usage).forEach(service => {
            total += this.usage[service].totalCost;
        });
        return total;
    }
}

// Initialize managers
const keyManager = new KeyManager();
const usageTracker = new UsageTracker();

// Export configuration and utilities
module.exports = {
    apiKeys,
    validateAPIKeys,
    maskAPIKey,
    keyManager,
    usageTracker,
    rateLimits
};