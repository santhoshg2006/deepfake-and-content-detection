const express = require('express');
const { upload, handleUploadErrors, validateUpload } = require('./upload');
const imageController = require('./imageController');
const videoController = require('./videoController');
const audioController = require('./audioController');

const router = express.Router();

router.post('/image', upload.single('file'), handleUploadErrors, validateUpload, imageController.analyzeImage);
router.post('/video', upload.single('file'), handleUploadErrors, validateUpload, videoController.analyzeVideo);
router.post('/audio', upload.single('file'), handleUploadErrors, validateUpload, audioController.analyzeAudio);

module.exports = router;