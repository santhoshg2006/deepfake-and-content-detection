const { apiKeys } = require('./api-keys');

class OpenAIService {
    async analyzeText(text) {
        try {
            console.log('🔍 Analyzing text with OpenAI...');
            
            const response = await fetch(`${apiKeys.openai.baseURL}/chat/completions`, {
                method: 'POST',
                headers: {
                    'Authorization': `Bearer ${apiKeys.openai.apiKey}`,
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    model: 'gpt-4',
                    messages: [
                        {
                            role: "system",
                            content: `You are an expert AI content detector. Analyze the given text and provide a detailed assessment of whether it was AI-generated.
                            
                            IMPORTANT: Be very accurate and consistent. The same text should always get the same analysis result.
                            
                            CRITICAL ANALYSIS CRITERIA:
                            1. PERPLEXITY: How predictable is the text? AI text tends to have lower perplexity.
                            2. BURSTINESS: Variation in sentence structure and length. Human writing has more variation.
                            3. REPETITIVE PATTERNS: AI often repeats certain phrases or structures.
                            4. UNCOMMON WORD COMBINATIONS: AI may use unusual but technically correct phrasing.
                            5. CONSISTENCY: AI maintains perfect consistency, humans have minor inconsistencies.
                            6. EMOTIONAL DEPTH: Human writing has more emotional nuance.
                            7. CONTEXT AWARENESS: Human writing shows deeper contextual understanding.
                            
                            Provide a JSON response with this exact structure:
                            {
                                "confidence_score": 0.85,
                                "risk_level": "high",
                                "is_ai_generated": true,
                                "explanation": "Detailed analysis explaining the reasoning...",
                                "key_indicators": ["repetitive phrasing", "low perplexity", "perfect grammar"],
                                "human_likelihood": 0.15,
                                "analysis_method": "OpenAI GPT-4 Text Analysis"
                            }`
                        },
                        {
                            role: "user",
                            content: `Please analyze this text for AI generation:\n\n"${text.substring(0, 3000)}"`
                        }
                    ],
                    max_tokens: 800,
                    temperature: 0.1 // Low temperature for consistent results
                })
            });

            if (!response.ok) {
                throw new Error(`OpenAI API error: ${response.status}`);
            }

            const data = await response.json();
            const content = data.choices[0]?.message?.content;
            
            console.log('✅ OpenAI raw response:', content);

            try {
                const result = JSON.parse(content);
                return this.validateAndFormatResult(result, text);
            } catch (parseError) {
                console.error('JSON parse error, using fallback:', parseError);
                return this.consistentHeuristicAnalysis(text);
            }

        } catch (error) {
            console.error('❌ OpenAI Analysis Error:', error.message);
            return this.consistentHeuristicAnalysis(text);
        }
    }

    consistentHeuristicAnalysis(text) {
        // Consistent analysis based on text characteristics
        const words = text.split(/\s+/);
        const sentences = text.split(/[.!?]+/).filter(s => s.trim().length > 0);
        
        // Calculate various metrics
        const avgSentenceLength = words.length / Math.max(sentences.length, 1);
        const wordVariation = new Set(words).size / words.length;
        
        // Consistent scoring based on text characteristics
        let aiScore = 0;
        
        // AI indicators (consistent rules)
        if (avgSentenceLength > 18 && avgSentenceLength < 25) aiScore += 0.3;
        if (wordVariation < 0.5) aiScore += 0.4;
        if (this.countRepeatedPhrases(text) > 2) aiScore += 0.3;
        
        const confidence = Math.min(aiScore, 0.95);
        const isAIGenerated = confidence > 0.6;
        
        return {
            confidence_score: confidence,
            risk_level: this.getRiskLevel(confidence),
            is_ai_generated: isAIGenerated,
            explanation: `Heuristic analysis ${isAIGenerated ? 'detected strong indicators' : 'found minimal indicators'} of AI generation. ` +
                        `Text characteristics: ${wordVariation < 0.5 ? 'low vocabulary diversity' : 'good vocabulary variation'}.`,
            key_indicators: [
                `Vocabulary diversity: ${(wordVariation * 100).toFixed(1)}%`,
                `Average sentence length: ${avgSentenceLength.toFixed(1)} words`,
                `Repeated phrases: ${this.countRepeatedPhrases(text)}`
            ],
            human_likelihood: 1 - confidence,
            analysis_method: 'Consistent Heuristic Analysis',
            features_analyzed: [
                'Vocabulary analysis',
                'Sentence structure patterns',
                'Repetition detection'
            ]
        };
    }

    countRepeatedPhrases(text) {
        const words = text.toLowerCase().split(/\s+/);
        const phraseCount = {};
        let repeatedCount = 0;
        
        for (let i = 0; i < words.length - 2; i++) {
            const phrase = words.slice(i, i + 3).join(' ');
            phraseCount[phrase] = (phraseCount[phrase] || 0) + 1;
            if (phraseCount[phrase] === 2) repeatedCount++;
        }
        
        return repeatedCount;
    }

    validateAndFormatResult(result, originalText) {
        // Validate and ensure all required fields
        const validated = {
            confidence_score: Math.min(Math.max(result.confidence_score || 0.5, 0), 1),
            risk_level: result.risk_level || this.getRiskLevel(result.confidence_score),
            is_ai_generated: result.is_ai_generated || false,
            explanation: result.explanation || 'Analysis completed using AI detection algorithms.',
            key_indicators: result.key_indicators || ['Advanced pattern analysis'],
            human_likelihood: result.human_likelihood || (1 - (result.confidence_score || 0.5)),
            analysis_method: result.analysis_method || 'OpenAI GPT-4 Analysis',
            features_analyzed: [
                'Perplexity patterns',
                'Sentence structure variation', 
                'Semantic coherence',
                'Stylistic consistency'
            ]
        };

        return validated;
    }

    getRiskLevel(score) {
        if (score >= 0.8) return 'very high';
        if (score >= 0.7) return 'high';
        if (score >= 0.6) return 'medium';
        if (score >= 0.4) return 'low';
        return 'very low';
    }
}

module.exports = new OpenAIService();