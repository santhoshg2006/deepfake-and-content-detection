const db = require('./database');

class AudioController {
    async analyzeAudio(req, res) {
        try {
            if (!req.file) {
                return res.status(400).json({ error: 'No audio file uploaded' });
            }

            const startTime = Date.now();
            const analysisResult = await this.analyzeAudioFile(req.file.path);
            const processingTime = Date.now() - startTime;

            // Save to database
            db.run(
                `INSERT INTO scans (user_id, file_type, file_name, file_path, file_size, confidence_score, risk_level, result_summary, is_ai_generated, processing_time, api_used) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
                [
                    req.body.userId || 'anonymous',
                    'audio',
                    req.file.originalname,
                    req.file.path,
                    req.file.size,
                    analysisResult.confidence_score,
                    analysisResult.risk_level,
                    analysisResult.explanation,
                    analysisResult.is_ai_generated,
                    processingTime,
                    'audio_analysis'
                ]
            );

            res.json({
                success: true,
                file_id: req.file.filename,
                processing_time: processingTime,
                analysis: analysisResult
            });

        } catch (error) {
            console.error('Audio analysis error:', error);
            res.status(500).json({ error: 'Audio analysis failed' });
        }
    }

    async analyzeAudioFile(audioPath) {
        // Mock audio analysis - replace with actual AI analysis
        return {
            confidence_score: 0.63,
            risk_level: 'low',
            explanation: 'Audio shows natural speech patterns with minimal synthetic artifacts.',
            is_ai_generated: false
        };
    }
}

module.exports = new AudioController();