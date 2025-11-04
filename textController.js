const db = require('./database');
const openAI = require('./openAI');

class TextController {
    async analyzeText(req, res) {
        try {
            const { text, userId = 'anonymous' } = req.body;
            
            if (!text) {
                return res.status(400).json({ error: 'No text provided' });
            }

            const startTime = Date.now();
            const analysisResult = await openAI.analyzeText(text);
            const processingTime = Date.now() - startTime;

            // Save to database
            db.run(
                `INSERT INTO scans (user_id, file_type, file_name, file_size, confidence_score, risk_level, result_summary, is_ai_generated, processing_time, api_used) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
                [
                    userId,
                    'text',
                    'text_analysis',
                    text.length,
                    analysisResult.confidence_score,
                    analysisResult.risk_level,
                    analysisResult.explanation,
                    analysisResult.is_ai_generated,
                    processingTime,
                    'openai'
                ]
            );

            res.json({
                success: true,
                processing_time: processingTime,
                analysis: analysisResult
            });

        } catch (error) {
            console.error('Text analysis error:', error);
            res.status(500).json({ error: 'Text analysis failed' });
        }
    }
}

module.exports = new TextController();