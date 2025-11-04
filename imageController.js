const db = require('./database');
const hiveAI = require('./hiveAI');

class ImageController {
    async analyzeImage(req, res) {
        try {
            if (!req.file) {
                return res.status(400).json({ error: 'No image file uploaded' });
            }

            const startTime = Date.now();
            const analysisResult = await hiveAI.analyzeImage(req.file.path);
            const processingTime = Date.now() - startTime;

            // Save to database
            db.run(
                `INSERT INTO scans (user_id, file_type, file_name, file_path, file_size, confidence_score, risk_level, result_summary, is_ai_generated, processing_time, api_used) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
                [
                    req.body.userId || 'anonymous',
                    'image',
                    req.file.originalname,
                    req.file.path,
                    req.file.size,
                    analysisResult.confidence_score,
                    analysisResult.risk_level,
                    analysisResult.explanation,
                    analysisResult.is_ai_generated,
                    processingTime,
                    analysisResult.analysis_method
                ]
            );

            res.json({
                success: true,
                file_id: req.file.filename,
                processing_time: processingTime,
                analysis: analysisResult
            });

        } catch (error) {
            console.error('Image analysis error:', error);
            res.status(500).json({ error: 'Image analysis failed' });
        }
    }
}

module.exports = new ImageController();