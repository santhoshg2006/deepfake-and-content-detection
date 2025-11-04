const express = require('express');
const db = require('./database');

const router = express.Router();

router.get('/scans', (req, res) => {
    db.all(`SELECT * FROM scans ORDER BY upload_date DESC LIMIT 100`, (err, rows) => {
        if (err) {
            return res.status(500).json({ error: 'Database error' });
        }
        res.json(rows);
    });
});

router.get('/stats', (req, res) => {
    db.all(`SELECT file_type, COUNT(*) as count, AVG(confidence_score) as avg_score FROM scans GROUP BY file_type`, (err, rows) => {
        if (err) {
            return res.status(500).json({ error: 'Database error' });
        }
        res.json(rows);
    });
});

module.exports = router;