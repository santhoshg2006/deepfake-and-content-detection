const db = require('./database');
const videoProcessor = require('./videoProcessor');

class VideoController {
    async analyzeVideo(req, res) {
        try {
            if (!req.file) {
                return res.status(400).json({ error: 'No video file uploaded' });
            }

            const startTime = Date.now();
            
            // Extract frames and analyze
            const frames = await videoProcessor.extractFrames(req.file.path);
            const analysisResult = await this.analyzeFrames(frames);
            
            const processingTime = Date.now() - startTime;

            // Save to database
            db.run(
                `INSERT INTO scans (user_id, file_type, file_name, file_path, file_size, confidence_score, risk_level, result_summary, is_ai_generated, processing_time, api_used) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
                [
                    req.body.userId || 'anonymous',
                    'video',
                    req.file.originalname,
                    req.file.path,
                    req.file.size,
                    analysisResult.confidence_score,
                    analysisResult.risk_level,
                    analysisResult.summary,
                    analysisResult.is_ai_generated,
                    processingTime,
                    'frame_analysis'
                ]
            );

            // Cleanup frames
            videoProcessor.cleanupFrames(frames);

            res.json({
                success: true,
                file_id: req.file.filename,
                processing_time: processingTime,
                analysis: analysisResult
            });

        } catch (error) {
            console.error('Video analysis error:', error);
            res.status(500).json({ error: 'Video analysis failed' });
        }
    }

    async analyzeFrames(frames) {
        // Mock frame analysis - replace with actual AI analysis
        const flaggedFrames = frames.slice(0, Math.min(3, frames.length));
        
        return {
            confidence_score: 0.72,
            risk_level: 'medium',
            summary: `${flaggedFrames.length} out of ${frames.length} frames show potential manipulation`,
            is_ai_generated: false,
            flagged_frames: flaggedFrames.length
        };
    }
}

module.exports = new VideoController();