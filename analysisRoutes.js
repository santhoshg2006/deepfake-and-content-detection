const express = require('express');
const textController = require('./textController');

const router = express.Router();

router.post('/text', textController.analyzeText);

module.exports = router;