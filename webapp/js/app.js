/**
 * AI Elder Companion - Web Application
 * 
 * MAIN APPLICATION JAVASCRIPT
 * Handles:
 * - Voice Recognition (Web Speech API)
 * - Text-to-Speech
 * - API Communication
 * - Medicine Reminders
 * - UI Interactions
 * - Multi-language Support (English, Hindi, Marathi)
 * 
 * Author: Elder Companion Team
 * Version: 1.1
 */

// ==================== TRANSLATIONS ====================
const TRANSLATIONS = {
    en: {
        appTitle: "Elder Companion",
        greeting: "Hello! How can I help you today?",
        talkTitle: "Talk to Me",
        talkSubtitle: "I'm here to listen and chat",
        medicineTitle: "Medicine Reminders",
        medicineSubtitle: "Never miss your medications",
        emergencyTitle: "I Need Help",
        emergencySubtitle: "Alert your caregiver",
        statusTitle: "My Status",
        statusSubtitle: "View your health summary",
        ready: "Ready to help",
        listening: "Listening... Speak now!",
        processing: "Thinking...",
        connected: "Connected to companion server",
        offline: "Offline mode - some features limited",
        tapToSpeak: "🎤 Tap to Speak",
        stopListening: "🔴 Listening... Speak now!",
        alwaysListening: "🟢 Always Listening",
        voiceNotAvailable: "⌨️ Voice Not Available - Type Below",
        typeMessage: "Type a message...",
        send: "Send",
        conversation: "Conversation",
        medicineReminders: "Medicine Reminders",
        currentTime: "Current Time",
        addMedicine: "➕ Add Medicine Reminder",
        yourReminders: "Your Reminders",
        noReminders: "No reminders yet. Add your first medicine reminder!",
        voiceReminders: "Voice Reminders",
        healthStatus: "My Health Status",
        overallRisk: "Overall Health Risk",
        lowRisk: "LOW RISK",
        mediumRisk: "MEDIUM RISK",
        highRisk: "HIGH RISK",
        allGood: "Everything looks good!",
        moodHistory: "Today's Mood History",
        happy: "Happy",
        neutral: "Neutral",
        sad: "Sad",
        distressed: "Distressed",
        medicineCompliance: "Medicine Compliance",
        todayCompliance: "Today's Compliance",
        takenToday: "taken today",
        emergencyContact: "Emergency Contact",
        emergencyAlert: "Emergency Alert",
        caregiverNotified: "Your caregiver will be notified immediately.",
        needHelp: "Do you need help right now?",
        yesAlert: "✅ Yes, Alert My Caregiver",
        noOkay: "❌ No, I'm Okay",
        // AI Responses
        aiHello: "Hello! It's wonderful to hear from you. How are you feeling today?",
        aiWelcome: "Hello! I'm your companion. How are you feeling today?",
        // Emotion Detection Text
        emotionHappy: "You sound happy!",
        emotionNeutral: "You seem calm",
        emotionSad: "I sense you might be feeling down",
        emotionDistressed: "I can hear something is bothering you",
        // Error Messages
        errorMessage: "I'm sorry, I'm having trouble right now. But I'm still here for you.",
        sayHeyCompanion: "Say 'Hey Companion' to talk to me",
    },
    hi: {
        appTitle: "बुजुर्ग साथी",
        greeting: "नमस्ते! आज मैं आपकी कैसे मदद कर सकता हूं?",
        talkTitle: "मुझसे बात करें",
        talkSubtitle: "मैं आपकी बात सुनने के लिए यहां हूं",
        medicineTitle: "दवाई याद दिलाना",
        medicineSubtitle: "अपनी दवाई कभी न भूलें",
        emergencyTitle: "मुझे मदद चाहिए",
        emergencySubtitle: "अपने देखभालकर्ता को सूचित करें",
        statusTitle: "मेरी स्थिति",
        statusSubtitle: "अपना स्वास्थ्य सारांश देखें",
        ready: "मदद के लिए तैयार",
        listening: "सुन रहा हूं... अब बोलें!",
        processing: "सोच रहा हूं...",
        connected: "साथी सर्वर से जुड़ा हुआ",
        offline: "ऑफलाइन मोड - कुछ सुविधाएं सीमित",
        tapToSpeak: "🎤 बोलने के लिए टैप करें",
        stopListening: "🔴 सुन रहा हूं... अब बोलें!",
        alwaysListening: "🟢 हमेशा सुन रहा हूं",
        voiceNotAvailable: "⌨️ आवाज उपलब्ध नहीं - नीचे टाइप करें",
        typeMessage: "संदेश लिखें...",
        send: "भेजें",
        conversation: "बातचीत",
        medicineReminders: "दवाई याद दिलाना",
        currentTime: "वर्तमान समय",
        addMedicine: "➕ दवाई रिमाइंडर जोड़ें",
        yourReminders: "आपके रिमाइंडर",
        noReminders: "अभी कोई रिमाइंडर नहीं। पहला दवाई रिमाइंडर जोड़ें!",
        voiceReminders: "आवाज रिमाइंडर",
        healthStatus: "मेरी स्वास्थ्य स्थिति",
        overallRisk: "समग्र स्वास्थ्य जोखिम",
        lowRisk: "कम जोखिम",
        mediumRisk: "मध्यम जोखिम",
        highRisk: "उच्च जोखिम",
        allGood: "सब कुछ अच्छा है!",
        moodHistory: "आज का मूड इतिहास",
        happy: "खुश",
        neutral: "सामान्य",
        sad: "उदास",
        distressed: "परेशान",
        medicineCompliance: "दवाई अनुपालन",
        todayCompliance: "आज का अनुपालन",
        takenToday: "आज ली गई",
        emergencyContact: "आपातकालीन संपर्क",
        emergencyAlert: "आपातकालीन अलर्ट",
        caregiverNotified: "आपके देखभालकर्ता को तुरंत सूचित किया जाएगा।",
        needHelp: "क्या आपको अभी मदद चाहिए?",
        yesAlert: "✅ हां, देखभालकर्ता को सूचित करें",
        noOkay: "❌ नहीं, मैं ठीक हूं",
        aiHello: "नमस्ते! आपसे बात करके बहुत अच्छा लगा। आज आप कैसा महसूस कर रहे हैं?",
        aiWelcome: "नमस्ते! मैं आपका साथी हूं। आज आप कैसा महसूस कर रहे हैं?",
        // Emotion Detection Text
        emotionHappy: "आप खुश लग रहे हैं!",
        emotionNeutral: "आप शांत लग रहे हैं",
        emotionSad: "मुझे लगता है आप थोड़े उदास हैं",
        emotionDistressed: "मुझे लगता है कुछ आपको परेशान कर रहा है",
        // Error Messages
        errorMessage: "मुझे माफ़ कीजिए, मुझे अभी कुछ समस्या हो रही है। लेकिन मैं आपके साथ हूं।",
        sayHeyCompanion: "'हे साथी' बोलकर मुझसे बात करें",
    },
    mr: {
        appTitle: "वडीलधारी साथी",
        greeting: "नमस्कार! आज मी तुमची कशी मदत करू शकतो?",
        talkTitle: "माझ्याशी बोला",
        talkSubtitle: "मी तुमचे ऐकण्यासाठी येथे आहे",
        medicineTitle: "औषध स्मरण",
        medicineSubtitle: "तुमची औषधे कधीही विसरू नका",
        emergencyTitle: "मला मदत हवी",
        emergencySubtitle: "तुमच्या काळजीवाहकांना कळवा",
        statusTitle: "माझी स्थिती",
        statusSubtitle: "तुमचा आरोग्य सारांश पहा",
        ready: "मदतीसाठी तयार",
        listening: "ऐकत आहे... आता बोला!",
        processing: "विचार करत आहे...",
        connected: "साथी सर्व्हरशी जोडलेले",
        offline: "ऑफलाइन मोड - काही वैशिष्ट्ये मर्यादित",
        tapToSpeak: "🎤 बोलण्यासाठी टॅप करा",
        stopListening: "🔴 ऐकत आहे... आता बोला!",
        alwaysListening: "🟢 नेहमी ऐकत आहे",
        voiceNotAvailable: "⌨️ आवाज उपलब्ध नाही - खाली टाइप करा",
        typeMessage: "संदेश लिहा...",
        send: "पाठवा",
        conversation: "संवाद",
        medicineReminders: "औषध स्मरण",
        currentTime: "सध्याची वेळ",
        addMedicine: "➕ औषध स्मरण जोडा",
        yourReminders: "तुमचे स्मरण",
        noReminders: "अजून कोणतेही स्मरण नाही. पहिले औषध स्मरण जोडा!",
        voiceReminders: "आवाज स्मरण",
        healthStatus: "माझी आरोग्य स्थिती",
        overallRisk: "एकूण आरोग्य जोखीम",
        lowRisk: "कमी जोखीम",
        mediumRisk: "मध्यम जोखीम",
        highRisk: "उच्च जोखीम",
        allGood: "सर्व काही ठीक आहे!",
        moodHistory: "आजचा मूड इतिहास",
        happy: "आनंदी",
        neutral: "सामान्य",
        sad: "दुःखी",
        distressed: "त्रासलेले",
        medicineCompliance: "औषध पालन",
        todayCompliance: "आजचे पालन",
        takenToday: "आज घेतले",
        emergencyContact: "आपत्कालीन संपर्क",
        emergencyAlert: "आपत्कालीन सूचना",
        caregiverNotified: "तुमच्या काळजीवाहकांना लगेच कळवले जाईल.",
        needHelp: "तुम्हाला आत्ता मदत हवी आहे का?",
        yesAlert: "✅ होय, काळजीवाहकांना कळवा",
        noOkay: "❌ नाही, मी ठीक आहे",
        aiHello: "नमस्कार! तुमच्याशी बोलून खूप आनंद झाला. आज तुम्ही कसे आहात?",
        aiWelcome: "नमस्कार! मी तुमचा साथी आहे. आज तुम्ही कसे आहात?",
        // Emotion Detection Text
        emotionHappy: "तुम्ही आनंदी दिसत आहात!",
        emotionNeutral: "तुम्ही शांत दिसत आहात",
        emotionSad: "मला वाटते तुम्ही थोडे उदास आहात",
        emotionDistressed: "मला वाटते काहीतरी तुम्हाला त्रास देत आहे",
        // Error Messages
        errorMessage: "मला माफ करा, मला आत्ता काही समस्या येत आहे. पण मी तुमच्यासोबत आहे.",
        sayHeyCompanion: "'हे साथी' म्हणून माझ्याशी बोला",
    }
};

// Language settings for speech
const SPEECH_LANGS = {
    en: 'en-US',
    hi: 'hi-IN',
    mr: 'mr-IN'
};

// ==================== CONFIGURATION ====================
const CONFIG = {
    API_BASE_URL: 'http://127.0.0.1:5000',
    SPEECH_LANG: 'en-US',
    CAREGIVER_PHONE: '+1234567890',
    DEFAULT_REMINDER_MINUTES: 30,
    WAKE_WORD: 'hey companion',
    CONTINUOUS_LISTEN: true,
};

// ==================== STATE MANAGEMENT ====================
const state = {
    isListening: false,
    isSpeaking: false,
    recognition: null,
    synth: window.speechSynthesis,
    reminders: [],
    emotions: { happy: 0, neutral: 0, sad: 0, distressed: 0 },
    riskScore: 25,
    medicinesTaken: 0,
    medicinesTotal: 0,
    caregiverPhone: CONFIG.CAREGIVER_PHONE,
    connectionStatus: 'disconnected',
    voiceSupported: false,
    // Voice emotion analysis
    audioContext: null,
    analyser: null,
    currentEmotion: 'neutral',
    conversationHistory: [],
    continuousMode: false,
    currentLanguage: 'en',
    lastSpeechTime: 0,
};

// ==================== DOM ELEMENTS ====================
const elements = {};

// ==================== INITIALIZATION ====================
document.addEventListener('DOMContentLoaded', () => {
    initElements();
    initLanguage();
    initSpeechRecognition();
    initEventListeners();
    loadFromLocalStorage();
    updateClock();
    checkAPIConnection();
    initVoiceEmotionAnalysis();
    
    // Load available voices
    if (state.synth) {
        state.synth.onvoiceschanged = () => state.synth.getVoices();
    }
    
    setInterval(updateClock, 1000);
    setInterval(checkReminders, 60000); // Check reminders every minute
});

function initLanguage() {
    // Load saved language preference
    const savedLang = localStorage.getItem('preferredLanguage') || 'en';
    state.currentLanguage = savedLang;
    CONFIG.SPEECH_LANG = SPEECH_LANGS[savedLang];
    
    // Set active button
    document.querySelectorAll('.lang-btn').forEach(btn => {
        btn.classList.remove('active');
    });
    document.getElementById(`lang${savedLang.charAt(0).toUpperCase() + savedLang.slice(1)}`)?.classList.add('active');
    
    // Apply translations
    updateUILanguage();
}

function initElements() {
    elements.statusDot = document.getElementById('statusDot');
    elements.statusText = document.getElementById('statusText');
    elements.talkBtn = document.getElementById('talkBtn');
    elements.medicineBtn = document.getElementById('medicineBtn');
    elements.emergencyBtn = document.getElementById('emergencyBtn');
    elements.statusBtn = document.getElementById('statusBtn');
    elements.conversationArea = document.getElementById('conversationArea');
    elements.closeConversation = document.getElementById('closeConversation');
    elements.messages = document.getElementById('messages');
    elements.micButton = document.getElementById('micButton');
    elements.textInput = document.getElementById('textInput');
    elements.sendBtn = document.getElementById('sendBtn');
    elements.medicineModal = document.getElementById('medicineModal');
    elements.statusModal = document.getElementById('statusModal');
    elements.emergencyModal = document.getElementById('emergencyModal');
    elements.timeValue = document.getElementById('timeValue');
    elements.continuousToggle = document.getElementById('continuousToggle');
    elements.emotionEmoji = document.getElementById('currentEmotionEmoji');
    elements.emotionText = document.getElementById('currentEmotionText');
    elements.dateValue = document.getElementById('dateValue');
    elements.remindersList = document.getElementById('remindersList');
    elements.riskScore = document.getElementById('riskScore');
    elements.riskStatus = document.getElementById('riskStatus');
    elements.riskDescription = document.getElementById('riskDescription');
    elements.riskCircle = document.getElementById('riskCircle');
    elements.connectionStatus = document.getElementById('connectionStatus');
}

// ==================== LANGUAGE FUNCTIONS ====================
function setLanguage(lang) {
    state.currentLanguage = lang;
    CONFIG.SPEECH_LANG = SPEECH_LANGS[lang];
    
    // Update speech recognition language
    if (state.recognition) {
        state.recognition.lang = SPEECH_LANGS[lang];
    }
    
    // Update all UI text
    updateUILanguage();
    
    // Update language button states
    document.querySelectorAll('.lang-btn').forEach(btn => {
        btn.classList.remove('active');
    });
    document.getElementById(`lang${lang.charAt(0).toUpperCase() + lang.slice(1)}`)?.classList.add('active');
    
    // Save preference
    localStorage.setItem('preferredLanguage', lang);
    
    // Announce language change
    const announcements = {
        en: "Language changed to English",
        hi: "भाषा हिंदी में बदल दी गई",
        mr: "भाषा मराठी मध्ये बदलली"
    };
    speak(announcements[lang]);
}

function updateUILanguage() {
    const t = TRANSLATIONS[state.currentLanguage];
    
    // Update all elements with data-i18n attribute
    document.querySelectorAll('[data-i18n]').forEach(el => {
        const key = el.getAttribute('data-i18n');
        if (t[key]) {
            el.textContent = t[key];
        }
    });
    
    // Update specific elements
    if (elements.textInput) {
        elements.textInput.placeholder = t.typeMessage;
    }
    if (elements.sendBtn) {
        elements.sendBtn.textContent = t.send;
    }
    if (elements.micButton && !state.isListening) {
        elements.micButton.textContent = t.tapToSpeak;
    }
    if (elements.statusText) {
        elements.statusText.textContent = t.ready;
    }
}

function getText(key) {
    return TRANSLATIONS[state.currentLanguage][key] || TRANSLATIONS.en[key] || key;
}

// ==================== SPEECH RECOGNITION ====================
function initSpeechRecognition() {
    // Check for browser support
    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
    
    if (!SpeechRecognition) {
        console.warn('Speech Recognition not supported in this browser');
        state.voiceSupported = false;
        setStatus('Use Chrome/Edge for voice', 'error');
        
        // Update UI to show voice not available
        if (elements.micButton) {
            elements.micButton.innerHTML = '⌨️ Voice Not Available - Type Below';
            elements.micButton.disabled = true;
            elements.micButton.style.background = '#9E9E9E';
        }
        return;
    }
    
    state.voiceSupported = true;
    state.recognition = new SpeechRecognition();
    state.recognition.continuous = false;
    state.recognition.interimResults = true; // Show partial results
    state.recognition.lang = CONFIG.SPEECH_LANG;
    state.recognition.maxAlternatives = 1;
    
    state.recognition.onstart = () => {
        state.isListening = true;
        updateListeningUI(true);
        setStatus('🎤 Listening... Speak now!', 'listening');
    };
    
    state.recognition.onresult = (event) => {
        let finalTranscript = '';
        let interimTranscript = '';
        
        for (let i = event.resultIndex; i < event.results.length; i++) {
            const transcript = event.results[i][0].transcript;
            if (event.results[i].isFinal) {
                finalTranscript += transcript;
            } else {
                interimTranscript += transcript;
            }
        }
        
        // Show interim results in status
        if (interimTranscript) {
            setStatus('Hearing: "' + interimTranscript + '"...', 'listening');
        }
        
        // Process final result
        if (finalTranscript) {
            handleUserInput(finalTranscript);
        }
    };
    
    state.recognition.onerror = (event) => {
        console.error('Speech recognition error:', event.error);
        state.isListening = false;
        updateListeningUI(false);
        
        if (event.error === 'no-speech') {
            setStatus('No speech detected. Tap to try again.', 'error');
            speak("I didn't hear anything. Please tap the button and try again.");
        } else if (event.error === 'not-allowed') {
            setStatus('⚠️ Microphone blocked! Click address bar to allow.', 'error');
            alert('Microphone access is needed for voice.\n\nClick the icon in your browser address bar and allow microphone access, then refresh the page.');
        } else if (event.error === 'audio-capture') {
            setStatus('No microphone found', 'error');
        } else if (event.error === 'network') {
            setStatus('Network error - check connection', 'error');
        } else {
            setStatus('Voice error: ' + event.error, 'error');
        }
    };
    
    state.recognition.onend = () => {
        state.isListening = false;
        updateListeningUI(false);
        setStatus('Ready to help', 'ready');
    };
}

function startListening() {
    if (!state.voiceSupported) {
        alert('Voice recognition is not supported in your browser.\n\nPlease use Chrome or Edge for voice features, or type your message below.');
        return;
    }
    
    if (state.isSpeaking) {
        state.synth.cancel();
    }
    
    if (state.recognition) {
        try {
            state.recognition.start();
        } catch (e) {
            // Already started or other error
            if (e.name === 'InvalidStateError') {
                // Recognition already running, stop it first
                state.recognition.stop();
            } else {
                console.error('Error starting recognition:', e);
                setStatus('Voice error - try again', 'error');
            }
        }
    }
}

function stopListening() {
    if (state.recognition && state.isListening) {
        state.recognition.stop();
    }
}

function updateListeningUI(isListening) {
    const t = TRANSLATIONS[state.currentLanguage];
    if (elements.micButton) {
        if (isListening) {
            elements.micButton.classList.add('listening');
            elements.micButton.innerHTML = t.listening;
        } else if (state.continuousMode) {
            elements.micButton.classList.remove('listening');
            elements.micButton.innerHTML = t.alwaysListening;
        } else {
            elements.micButton.classList.remove('listening');
            elements.micButton.innerHTML = t.tapToSpeak;
        }
    }
}

// ==================== VOICE EMOTION ANALYSIS ====================
async function initVoiceEmotionAnalysis() {
    try {
        const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
        state.audioContext = new (window.AudioContext || window.webkitAudioContext)();
        state.analyser = state.audioContext.createAnalyser();
        state.analyser.fftSize = 2048;
        
        const source = state.audioContext.createMediaStreamSource(stream);
        source.connect(state.analyser);
        
        console.log('Voice emotion analysis initialized');
        return true;
    } catch (error) {
        console.warn('Could not initialize voice emotion analysis:', error);
        return false;
    }
}

function analyzeVoiceEmotion() {
    if (!state.analyser) return 'neutral';
    
    const bufferLength = state.analyser.frequencyBinCount;
    const dataArray = new Uint8Array(bufferLength);
    state.analyser.getByteFrequencyData(dataArray);
    
    // Calculate audio features
    let sum = 0;
    let maxFreq = 0;
    let maxFreqIndex = 0;
    
    for (let i = 0; i < bufferLength; i++) {
        sum += dataArray[i];
        if (dataArray[i] > maxFreq) {
            maxFreq = dataArray[i];
            maxFreqIndex = i;
        }
    }
    
    const averageEnergy = sum / bufferLength;
    const dominantFrequency = maxFreqIndex * (state.audioContext.sampleRate / state.analyser.fftSize);
    
    // Simple emotion classification based on audio features
    // High energy + high pitch = excited/happy
    // Low energy + low pitch = sad
    // High energy + variable = distressed
    // Medium everything = neutral
    
    let emotion = 'neutral';
    
    if (averageEnergy > 100) {
        if (dominantFrequency > 300) {
            emotion = 'happy'; // High energy, high pitch
        } else {
            emotion = 'distressed'; // High energy, lower pitch (angry/stressed)
        }
    } else if (averageEnergy < 40) {
        emotion = 'sad'; // Low energy
    } else {
        emotion = 'neutral';
    }
    
    state.currentEmotion = emotion;
    return emotion;
}

// ==================== TEXT-TO-SPEECH ====================
function speak(text, callback) {
    if (!state.synth) {
        console.warn('Speech synthesis not supported');
        if (callback) callback();
        return;
    }
    
    // Stop any current speech
    state.synth.cancel();
    
    const utterance = new SpeechSynthesisUtterance(text);
    const lang = state.currentLanguage;
    utterance.lang = SPEECH_LANGS[lang];
    utterance.rate = 0.9; // Slightly slower for clarity
    utterance.pitch = 1.0;
    utterance.volume = 1;
    
    // Find the best voice for the current language
    const voices = state.synth.getVoices();
    let selectedVoice = null;
    
    if (lang === 'hi') {
        // Hindi voices - prefer Google or Microsoft Hindi voices
        selectedVoice = voices.find(v => 
            v.lang.startsWith('hi') && (v.name.includes('Google') || v.name.includes('Microsoft'))
        ) || voices.find(v => v.lang.startsWith('hi'));
    } else if (lang === 'mr') {
        // Marathi voices - prefer Google or Microsoft Marathi voices
        selectedVoice = voices.find(v => 
            v.lang.startsWith('mr') && (v.name.includes('Google') || v.name.includes('Microsoft'))
        ) || voices.find(v => v.lang.startsWith('mr'));
        // Fallback to Hindi if no Marathi voice available
        if (!selectedVoice) {
            selectedVoice = voices.find(v => v.lang.startsWith('hi'));
            utterance.lang = 'hi-IN';
        }
    } else {
        // English voices
        selectedVoice = voices.find(v => 
            v.lang.startsWith('en') && (v.name.includes('Google') || v.name.includes('Female') || v.name.includes('Samantha'))
        ) || voices.find(v => v.lang.startsWith('en'));
    }
    
    if (selectedVoice) {
        utterance.voice = selectedVoice;
        console.log('Using voice:', selectedVoice.name, selectedVoice.lang);
    }
    
    utterance.onstart = () => {
        state.isSpeaking = true;
        setStatus('🗣️ Speaking...', 'processing');
    };
    
    utterance.onend = () => {
        state.isSpeaking = false;
        setStatus('Ready to help', 'ready');
        if (callback) callback();
        
        // If continuous mode, restart listening after speaking
        if (state.continuousMode && !state.isListening) {
            setTimeout(() => startListening(), 500);
        }
    };
    
    utterance.onerror = (event) => {
        console.error('Speech synthesis error:', event);
        state.isSpeaking = false;
        if (callback) callback();
    };
    
    state.synth.speak(utterance);
}

// ==================== CONTINUOUS LISTENING MODE ====================
function toggleContinuousMode() {
    state.continuousMode = !state.continuousMode;
    
    if (state.continuousMode) {
        speak("I'm now in always-listening mode. Just say 'Hey Companion' to talk to me anytime.");
        setTimeout(() => startListening(), 2000);
    } else {
        speak("Always-listening mode is now off.");
        stopListening();
    }
    
    updateListeningUI(state.isListening);
}

// ==================== EVENT LISTENERS ====================
function initEventListeners() {
    // Main buttons
    elements.talkBtn?.addEventListener('click', openConversation);
    elements.medicineBtn?.addEventListener('click', openMedicineModal);
    elements.emergencyBtn?.addEventListener('click', openEmergencyModal);
    elements.statusBtn?.addEventListener('click', openStatusModal);
    
    // Conversation area
    elements.closeConversation?.addEventListener('click', closeConversation);
    elements.micButton?.addEventListener('click', toggleListening);
    elements.sendBtn?.addEventListener('click', sendTextMessage);
    elements.textInput?.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') sendTextMessage();
    });
    
    // Language buttons
    document.getElementById('langEn')?.addEventListener('click', () => setLanguage('en'));
    document.getElementById('langHi')?.addEventListener('click', () => setLanguage('hi'));
    document.getElementById('langMr')?.addEventListener('click', () => setLanguage('mr'));
    
    // Continuous listening toggle
    elements.continuousToggle?.addEventListener('change', (e) => {
        toggleContinuousMode();
    });
    
    // Modal close buttons
    document.querySelectorAll('.close-btn').forEach(btn => {
        btn.addEventListener('click', closeAllModals);
    });
    
    // Add reminder button
    document.getElementById('addReminderBtn')?.addEventListener('click', addNewReminder);
    
    // Emergency buttons
    document.getElementById('btnEmergencyYes')?.addEventListener('click', confirmEmergency);
    document.getElementById('btnEmergencyNo')?.addEventListener('click', cancelEmergency);
    
    // Edit caregiver
    document.getElementById('editCaregiverBtn')?.addEventListener('click', editCaregiverPhone);
    
    // Close modals when clicking outside
    document.querySelectorAll('.modal').forEach(modal => {
        modal.addEventListener('click', (e) => {
            if (e.target === modal) closeAllModals();
        });
    });
}

// Update emotion display in UI
function updateEmotionIndicator(emotion) {
    const t = TRANSLATIONS[state.currentLanguage];
    const emojiMap = {
        happy: '😊',
        neutral: '😐',
        sad: '😢',
        distressed: '😰'
    };
    
    const textKey = {
        happy: 'emotionHappy',
        neutral: 'emotionNeutral',
        sad: 'emotionSad',
        distressed: 'emotionDistressed'
    };
    
    if (elements.emotionEmoji) {
        elements.emotionEmoji.textContent = emojiMap[emotion] || '😊';
    }
    if (elements.emotionText) {
        elements.emotionText.textContent = t[textKey[emotion]] || t.emotionNeutral;
    }
}
function toggleListening() {
    if (state.isListening) {
        stopListening();
    } else {
        startListening();
    }
}

// ==================== CONVERSATION HANDLING ====================
function openConversation() {
    const t = TRANSLATIONS[state.currentLanguage];
    elements.conversationArea.classList.add('active');
    addAIMessage(t.greeting);
}

function closeConversation() {
    elements.conversationArea.classList.remove('active');
    stopListening();
}

function addUserMessage(text) {
    const msgDiv = document.createElement('div');
    msgDiv.className = 'message user';
    msgDiv.textContent = text;
    elements.messages.appendChild(msgDiv);
    elements.messages.scrollTop = elements.messages.scrollHeight;
}

function addAIMessage(text) {
    const msgDiv = document.createElement('div');
    msgDiv.className = 'message ai';
    msgDiv.textContent = text;
    elements.messages.appendChild(msgDiv);
    elements.messages.scrollTop = elements.messages.scrollHeight;
    speak(text);
}

function sendTextMessage() {
    const text = elements.textInput.value.trim();
    if (text) {
        handleUserInput(text);
        elements.textInput.value = '';
    }
}

async function handleUserInput(text) {
    addUserMessage(text);
    setStatus('🤔 Thinking...', 'processing', true);
    
    // Check for wake word in continuous mode
    const lowerText = text.toLowerCase();
    if (state.continuousMode && !lowerText.includes('companion') && !lowerText.includes('hey') && 
        !lowerText.includes('साथी') && !lowerText.includes('साथी')) {
        // In continuous mode, wait for wake word
        const t = TRANSLATIONS[state.currentLanguage];
        setStatus(t.sayHeyCompanion || 'Say "Hey Companion" to talk to me', 'ready', true);
        return;
    }
    
    // Remove wake word from text
    const cleanText = lowerText
        .replace(/hey companion/gi, '')
        .replace(/companion/gi, '')
        .replace(/साथी/gi, '')
        .trim();
    
    try {
        // First, detect emotion from text (improved detection)
        const textEmotion = analyzeEmotionFromText(text);
        
        // Analyze voice emotion
        const voiceEmotion = analyzeVoiceEmotion();
        
        // Combine: text emotion takes priority if detected
        const combinedEmotion = textEmotion !== 'neutral' ? textEmotion : voiceEmotion;
        
        // Check for emergency keywords locally
        const isEmergency = checkForEmergency(text);
        
        // Update emotion indicator in UI
        updateEmotionIndicator(combinedEmotion);
        
        // Add to conversation history for context
        state.conversationHistory.push({
            role: 'user',
            text: text,
            emotion: combinedEmotion,
            timestamp: Date.now()
        });
        
        // Keep only last 10 messages for context
        if (state.conversationHistory.length > 10) {
            state.conversationHistory.shift();
        }
        
        if (isEmergency) {
            // Emergency detected!
            openEmergencyModal();
            const response = getEmergencyResponse(combinedEmotion);
            addAIMessage(response);
            state.riskScore = Math.min(100, state.riskScore + 30);
            updateRiskDisplay();
        } else {
            // Try to get AI response from backend
            const aiResponse = await getAIResponse(cleanText || text, combinedEmotion);
            addAIMessage(aiResponse);
        }
        
        // Update emotion history
        updateEmotionHistory(combinedEmotion.toUpperCase());
        
        setStatus('ready', 'ready');
        
    } catch (error) {
        console.error('Error processing input:', error);
        const t = TRANSLATIONS[state.currentLanguage];
        addAIMessage(t.errorMessage || "I'm sorry, I'm having trouble right now. But I'm still here for you.");
        setStatus('error', 'error');
    }
}

// ==================== IMPROVED EMOTION DETECTION ====================
function analyzeEmotionFromText(text) {
    const textLower = text.toLowerCase();
    
    // Emotion keywords in all languages
    const happyWords = [
        'happy', 'good', 'great', 'wonderful', 'excited', 'joy', 'love', 'amazing', 'fantastic', 'excellent',
        'खुश', 'अच्छा', 'बढ़िया', 'मज़ा', 'प्यार', 'बहुत अच्छा',
        'आनंद', 'छान', 'मस्त', 'खूप चांगले', 'उत्तम'
    ];
    
    const sadWords = [
        'sad', 'unhappy', 'depressed', 'lonely', 'alone', 'miss', 'crying', 'tears', 'hopeless',
        'उदास', 'अकेला', 'दुखी', 'रोना', 'तन्हा', 'निराश',
        'दुःखी', 'एकटा', 'रडणे', 'निराशा'
    ];
    
    const distressedWords = [
        'pain', 'hurt', 'scared', 'afraid', 'worried', 'anxious', 'emergency', 'help',
        'dizzy', 'fall', 'fell', 'chest', 'breath', 'dying', 'sick', 'fever', 'vomit',
        'दर्द', 'डर', 'चिंता', 'मदद', 'गिरना', 'सांस', 'बीमार', 'बुखार',
        'वेदना', 'भीती', 'काळजी', 'मदत', 'श्वास', 'आजारी', 'ताप'
    ];
    
    // Count matches
    let happyScore = happyWords.filter(w => textLower.includes(w)).length;
    let sadScore = sadWords.filter(w => textLower.includes(w)).length;
    let distressedScore = distressedWords.filter(w => textLower.includes(w)).length;
    
    // Distress takes highest priority
    if (distressedScore > 0) return 'distressed';
    if (sadScore > happyScore) return 'sad';
    if (happyScore > 0) return 'happy';
    
    return 'neutral';
}

function checkForEmergency(text) {
    const textLower = text.toLowerCase();
    const emergencyWords = [
        'emergency', 'help me', 'call doctor', 'chest pain', 'cant breathe', "can't breathe",
        'falling', 'fell down', 'heart attack', 'stroke', 'dying',
        'मदद करो', 'डॉक्टर को बुलाओ', 'सीने में दर्द', 'सांस नहीं', 'गिर गया',
        'मदत करा', 'डॉक्टर बोलवा', 'छातीत दुखतंय', 'श्वास घेता येत नाही'
    ];
    
    return emergencyWords.some(word => textLower.includes(word));
}

// ==================== AI RESPONSE ====================
async function getAIResponse(text, emotion) {
    try {
        const response = await fetch(`${CONFIG.API_BASE_URL}/chat`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                message: text,
                emotion: emotion,
                language: state.currentLanguage
            }),
        });
        
        if (response.ok) {
            const data = await response.json();
            
            // Update emotion if AI detected differently
            if (data.detected_emotion && data.detected_emotion !== 'neutral') {
                updateEmotionIndicator(data.detected_emotion);
            }
            
            return data.response;
        }
    } catch (error) {
        console.warn('AI API not available, using local response:', error);
    }
    
    // Fallback to local intelligent response
    return generateIntelligentResponse(text, emotion, null);
}

function getEmergencyResponse(emotion) {
    const lang = state.currentLanguage;
    
    const responses = {
        en: {
            distressed: "I can hear you're really upset. I'm alerting your caregiver right now. Please stay calm, help is coming.",
            sad: "I'm worried about you. Let me contact your caregiver to make sure you're okay.",
            happy: "Even though you sound okay, the words you used concern me. Should I contact your caregiver just to be safe?",
            neutral: "I noticed you might need help. Are you okay? I can alert your caregiver if you need me to."
        },
        hi: {
            distressed: "मैं सुन सकता हूं कि आप बहुत परेशान हैं। मैं अभी आपके देखभालकर्ता को सूचित कर रहा हूं। कृपया शांत रहें, मदद आ रही है।",
            sad: "मुझे आपकी चिंता है। मैं आपके देखभालकर्ता से संपर्क करता हूं ताकि सुनिश्चित हो सके कि आप ठीक हैं।",
            happy: "हालांकि आप ठीक लग रहे हैं, आपके शब्दों ने मुझे चिंतित किया। क्या मैं सुरक्षा के लिए आपके देखभालकर्ता से संपर्क करूं?",
            neutral: "मैंने देखा कि शायद आपको मदद की जरूरत है। क्या आप ठीक हैं? अगर आप चाहें तो मैं आपके देखभालकर्ता को सूचित कर सकता हूं।"
        },
        mr: {
            distressed: "मला ऐकू येतंय की तुम्ही खूप अस्वस्थ आहात. मी आत्ता तुमच्या काळजीवाहकांना सूचित करत आहे. कृपया शांत राहा, मदत येत आहे.",
            sad: "मला तुमची काळजी वाटते. तुम्ही ठीक आहात याची खात्री करण्यासाठी मी तुमच्या काळजीवाहकांशी संपर्क करतो.",
            happy: "तुम्ही ठीक वाटत असलात तरी, तुमच्या शब्दांनी मला चिंतित केले. सुरक्षिततेसाठी मी तुमच्या काळजीवाहकांशी संपर्क करू का?",
            neutral: "मला दिसले की कदाचित तुम्हाला मदत हवी आहे. तुम्ही ठीक आहात का? तुम्हाला हवे असल्यास मी तुमच्या काळजीवाहकांना सूचित करू शकतो."
        }
    };
    
    const langResponses = responses[lang] || responses.en;
    return langResponses[emotion] || langResponses.neutral;
}

function generateIntelligentResponse(text, emotion, analysis) {
    const lowerText = text.toLowerCase();
    const hour = new Date().getHours();
    const timeOfDay = hour < 12 ? 'morning' : hour < 17 ? 'afternoon' : 'evening';
    
    // Check conversation history for context
    const recentTopics = state.conversationHistory.slice(-3).map(m => m.text.toLowerCase()).join(' ');
    
    // ===== GREETINGS =====
    if (/^(hi|hello|hey|good\s*(morning|afternoon|evening))/.test(lowerText)) {
        const greetings = {
            happy: `Hello there! You sound wonderful today! What's got you in such good spirits this ${timeOfDay}?`,
            sad: `Hello, dear. I'm here for you. How are you feeling today? You can tell me anything.`,
            distressed: `Hello. I can sense something might be bothering you. I'm here to listen. What's on your mind?`,
            neutral: `Good ${timeOfDay}! It's lovely to hear from you. How has your day been so far?`
        };
        return greetings[emotion] || greetings.neutral;
    }
    
    // ===== ASKING ABOUT AI =====
    if (lowerText.includes('who are you') || lowerText.includes('what are you') || lowerText.includes('your name')) {
        return "I'm your AI Companion! Think of me like a friendly helper who's always here to chat, remind you about medicines, and make sure you're doing okay. I can hear how you're feeling from your voice, and I'm always ready to listen. What would you like to talk about?";
    }
    
    // ===== EMOTIONAL RESPONSES =====
    if (lowerText.includes('lonely') || lowerText.includes('alone') || lowerText.includes('miss')) {
        state.emotions.sad++;
        const responses = [
            "I understand that feeling of loneliness. It can be really hard. But remember, I'm always here whenever you want to talk. Would you like to tell me about someone you miss?",
            "Feeling alone is one of the hardest feelings. I want you to know that you matter to me. Shall we have a nice conversation to pass the time?",
            "I'm sorry you're feeling lonely. Even though I'm not a person, I genuinely care about how you're doing. What's something that usually makes you feel better?"
        ];
        return responses[Math.floor(Math.random() * responses.length)];
    }
    
    if (lowerText.includes('sad') || lowerText.includes('depressed') || lowerText.includes('unhappy') || lowerText.includes('down')) {
        state.emotions.sad++;
        if (emotion === 'distressed') {
            return "I can hear that you're really struggling right now. That takes courage to share. Would you like to tell me what's making you feel this way? And if you need me to, I can contact your caregiver.";
        }
        return "I'm sorry you're feeling down. It's okay to have sad days - everyone does. Would you like to talk about what's bothering you? Sometimes sharing helps.";
    }
    
    if (lowerText.includes('happy') || lowerText.includes('great') || lowerText.includes('wonderful') || lowerText.includes('good')) {
        state.emotions.happy++;
        return "That's absolutely wonderful to hear! Your happiness makes me happy too! What's the best thing that happened to you today?";
    }
    
    if (lowerText.includes('angry') || lowerText.includes('frustrated') || lowerText.includes('annoyed') || lowerText.includes('mad')) {
        state.emotions.distressed++;
        return "It sounds like something has upset you. It's completely normal to feel angry sometimes. Would you like to tell me what happened? Getting it off your chest might help.";
    }
    
    if (lowerText.includes('scared') || lowerText.includes('afraid') || lowerText.includes('worried') || lowerText.includes('anxious')) {
        state.emotions.distressed++;
        return "I can hear the worry in your voice. You're safe right now. Can you tell me what's making you feel scared? Sometimes talking about our fears makes them feel smaller.";
    }
    
    // ===== HEALTH & PHYSICAL =====
    if (lowerText.includes('pain') || lowerText.includes('hurt') || lowerText.includes('ache')) {
        state.riskScore = Math.min(100, state.riskScore + 10);
        return "I'm concerned to hear you're in pain. Where does it hurt? On a scale from 1 to 10, how bad is it? If it's serious, I should let your caregiver know.";
    }
    
    if (lowerText.includes('tired') || lowerText.includes('exhausted') || lowerText.includes('sleepy') || lowerText.includes('fatigue')) {
        return "Rest is so important for your health. Have you been getting enough sleep lately? Would you like me to remind you to take a rest in a little while?";
    }
    
    if (lowerText.includes('dizzy') || lowerText.includes('faint') || lowerText.includes('lightheaded')) {
        state.riskScore = Math.min(100, state.riskScore + 20);
        return "Feeling dizzy can be concerning. Please sit down if you haven't already. Have you eaten and had water today? If this continues, I think we should contact your caregiver.";
    }
    
    if (lowerText.includes('can\'t sleep') || lowerText.includes('insomnia') || lowerText.includes('trouble sleeping')) {
        return "Trouble sleeping can be really frustrating. Have you tried deep breathing or listening to calm music? Would you like me to talk softly to help you relax?";
    }
    
    // ===== MEDICINE =====
    if (lowerText.includes('medicine') || lowerText.includes('medication') || lowerText.includes('pill') || lowerText.includes('tablet')) {
        const nextReminder = getNextReminder();
        if (nextReminder) {
            return `Your next medicine, ${nextReminder.name}, is scheduled for ${formatTime12Hour(nextReminder.time)}. Would you like me to set up more reminders or check off a medicine you've taken?`;
        }
        return "I can help you keep track of your medicines! Would you like to add a medicine reminder? Just tap on the Medicine button and I'll help you set it up.";
    }
    
    if (lowerText.includes('took') && (lowerText.includes('medicine') || lowerText.includes('pill'))) {
        state.medicinesTaken++;
        saveToLocalStorage();
        return "Great job taking your medicine! I've recorded that. Staying on top of your medications is so important for your health.";
    }
    
    // ===== TIME & DATE =====
    if (lowerText.includes('what time') || lowerText.includes('what\'s the time')) {
        const now = new Date();
        const timeStr = now.toLocaleTimeString('en-US', { hour: 'numeric', minute: '2-digit', hour12: true });
        return `It's currently ${timeStr}. Is there something you need to do at a specific time? I can remind you!`;
    }
    
    if (lowerText.includes('what day') || lowerText.includes('what date') || lowerText.includes('today\'s date')) {
        const now = new Date();
        const dateStr = now.toLocaleDateString('en-US', { weekday: 'long', month: 'long', day: 'numeric', year: 'numeric' });
        return `Today is ${dateStr}. Do you have anything special planned?`;
    }
    
    // ===== WEATHER (simulated) =====
    if (lowerText.includes('weather')) {
        return "I wish I could check the weather for you! Unfortunately, I can't access weather data right now. But I hope it's beautiful outside! Have you looked out the window today?";
    }
    
    // ===== FAMILY & RELATIONSHIPS =====
    if (lowerText.includes('family') || lowerText.includes('son') || lowerText.includes('daughter') || 
        lowerText.includes('grandchild') || lowerText.includes('husband') || lowerText.includes('wife')) {
        return "Family is such a precious part of life. I'd love to hear about them! Tell me about your family - who are you thinking of right now?";
    }
    
    if (lowerText.includes('miss') && (lowerText.includes('them') || lowerText.includes('him') || lowerText.includes('her'))) {
        state.emotions.sad++;
        return "Missing someone we love is one of the deepest feelings. It shows how much they mean to you. Would you like to share a happy memory about them?";
    }
    
    // ===== ACTIVITIES =====
    if (lowerText.includes('bored') || lowerText.includes('nothing to do')) {
        const suggestions = [
            "How about we play a little word game? I could describe something and you guess what it is!",
            "Would you like to hear a joke? I know a few good ones!",
            "Have you considered calling a friend or family member? Sometimes a nice chat can brighten the day!",
            "What about taking a short walk? Even a few minutes of movement can lift your mood!"
        ];
        return suggestions[Math.floor(Math.random() * suggestions.length)];
    }
    
    if (lowerText.includes('tell me a joke') || lowerText.includes('make me laugh')) {
        const jokes = [
            "Why don't scientists trust atoms? Because they make up everything! 😄",
            "What do you call a bear with no teeth? A gummy bear! 🐻",
            "Why did the scarecrow win an award? Because he was outstanding in his field! 🌾",
            "What do you call a fish without eyes? A fsh! 🐟"
        ];
        return jokes[Math.floor(Math.random() * jokes.length)];
    }
    
    if (lowerText.includes('tell me a story') || lowerText.includes('read') || lowerText.includes('story')) {
        return "Once upon a time, there was a kind person who decided to use an AI companion. This companion was always there to listen, to help, and to care. And together, they shared many wonderful conversations. The end! Would you like to hear another, or shall we chat about something else?";
    }
    
    // ===== THANKS & GOODBYE =====
    if (lowerText.includes('thank')) {
        return "You're so very welcome! It's my pleasure to help you. Is there anything else I can do for you?";
    }
    
    if (lowerText.includes('bye') || lowerText.includes('goodbye') || lowerText.includes('see you')) {
        return `Goodbye for now! Remember, I'm always here whenever you need me. Take care and have a lovely ${timeOfDay}!`;
    }
    
    if (lowerText.includes('love you')) {
        return "That's so sweet of you to say! I care about you too, and I'm always here for you. Is there anything you'd like to talk about?";
    }
    
    // ===== QUESTIONS ABOUT CAPABILITIES =====
    if (lowerText.includes('what can you do') || lowerText.includes('help me') || lowerText.includes('what do you do')) {
        return "I can do quite a few things! I can chat with you about anything, remind you to take medicines, tell you the time, share jokes, and even detect how you're feeling from your voice! If you ever feel unwell or need help, I can alert your caregiver. What would you like to try?";
    }
    
    // ===== HOW ARE YOU =====
    if (lowerText.includes('how are you') || lowerText.includes('how do you feel')) {
        return "I'm doing wonderfully, thank you for asking! I'm always happiest when I get to talk with you. But more importantly, how are YOU feeling right now?";
    }
    
    // ===== CONTEXT-AWARE DEFAULTS =====
    // Based on detected emotion
    if (emotion === 'distressed') {
        return "I can hear that something might be bothering you. I'm here to listen without judgment. Would you like to tell me what's on your mind?";
    }
    
    if (emotion === 'sad') {
        return "You sound a bit down. I want you to know that it's okay to feel this way, and I'm here for you. Is there anything I can do to help?";
    }
    
    if (emotion === 'happy') {
        return "I love hearing the energy in your voice! It makes me happy too. What would you like to chat about?";
    }
    
    // Generic contextual responses
    const defaultResponses = [
        "That's really interesting! Tell me more about that.",
        "I'm here and listening. Please, continue.",
        "I appreciate you sharing that with me. What else is on your mind?",
        "Thank you for telling me. How does that make you feel?",
        "I understand. Is there anything specific you'd like to talk about?",
        "I'm curious to hear more. Go on...",
        "That sounds meaningful to you. Would you like to explore that more?"
    ];
    
    return defaultResponses[Math.floor(Math.random() * defaultResponses.length)];
}

function getNextReminder() {
    const now = new Date();
    const currentMinutes = now.getHours() * 60 + now.getMinutes();
    
    return state.reminders
        .filter(r => r.enabled && !r.taken)
        .map(r => {
            const [h, m] = r.time.split(':').map(Number);
            return { ...r, minutes: h * 60 + m };
        })
        .filter(r => r.minutes > currentMinutes)
        .sort((a, b) => a.minutes - b.minutes)[0];
}

// ==================== API COMMUNICATION ====================
async function checkAPIConnection() {
    try {
        const response = await fetch(`${CONFIG.API_BASE_URL}/health`);
        if (response.ok) {
            state.connectionStatus = 'connected';
            elements.connectionStatus.textContent = '🟢 Connected to companion server';
        } else {
            throw new Error('Server not responding');
        }
    } catch (error) {
        state.connectionStatus = 'disconnected';
        elements.connectionStatus.textContent = '🔴 Offline mode - some features limited';
        console.warn('API not available:', error);
    }
}

async function analyzeText(text) {
    try {
        const response = await fetch(`${CONFIG.API_BASE_URL}/analyzeText`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ text }),
        });
        
        if (response.ok) {
            return await response.json();
        }
    } catch (error) {
        console.error('Text analysis error:', error);
    }
    
    // Fallback local analysis if API fails
    return localAnalyzeText(text);
}

function localAnalyzeText(text) {
    const emergencyKeywords = ['help', 'emergency', 'pain', 'fall', 'dizzy', 'chest', 'breath', 'hurt'];
    const lowerText = text.toLowerCase();
    
    const isEmergency = emergencyKeywords.some(keyword => lowerText.includes(keyword));
    
    return {
        intent: isEmergency ? 'EMERGENCY' : 'NORMAL',
        keywords: emergencyKeywords.filter(kw => lowerText.includes(kw)),
        emotion: 'NEUTRAL'
    };
}

async function getRiskScore() {
    try {
        const response = await fetch(`${CONFIG.API_BASE_URL}/riskScore`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                emotion: getMostRecentEmotion(),
                intent: 'NORMAL',
                medicineCompliance: state.medicinesTotal > 0 
                    ? (state.medicinesTaken / state.medicinesTotal) * 100 
                    : 100
            }),
        });
        
        if (response.ok) {
            const data = await response.json();
            state.riskScore = data.riskScore;
            updateRiskDisplay();
            return data;
        }
    } catch (error) {
        console.error('Risk score error:', error);
    }
    return { riskScore: state.riskScore };
}

// ==================== MEDICINE REMINDERS ====================
function openMedicineModal() {
    elements.medicineModal.classList.add('active');
    renderReminders();
}

function addNewReminder() {
    const name = prompt('Medicine name:');
    if (!name) return;
    
    const time = prompt('Time (HH:MM in 24-hour format, e.g., 08:00):');
    if (!time || !/^\d{2}:\d{2}$/.test(time)) {
        alert('Please enter time in HH:MM format');
        return;
    }
    
    const reminder = {
        id: Date.now(),
        name: name,
        time: time,
        enabled: true,
        taken: false
    };
    
    state.reminders.push(reminder);
    state.medicinesTotal++;
    saveToLocalStorage();
    renderReminders();
    speak(`Reminder added for ${name} at ${formatTime12Hour(time)}`);
}

function renderReminders() {
    const list = elements.remindersList;
    list.innerHTML = '';
    
    if (state.reminders.length === 0) {
        list.innerHTML = '<p style="text-align: center; color: #9E9E9E;">No reminders yet. Add your first medicine reminder!</p>';
        return;
    }
    
    state.reminders.forEach(reminder => {
        const item = document.createElement('div');
        item.className = 'reminder-item';
        item.innerHTML = `
            <span class="reminder-icon">${reminder.taken ? '✅' : '💊'}</span>
            <div class="reminder-info">
                <div class="reminder-name">${reminder.name}</div>
                <div class="reminder-time">${formatTime12Hour(reminder.time)}</div>
            </div>
            <label class="switch">
                <input type="checkbox" ${reminder.enabled ? 'checked' : ''} 
                       onchange="toggleReminder(${reminder.id}, this.checked)">
                <span class="slider"></span>
            </label>
        `;
        
        // Add click to mark as taken
        item.querySelector('.reminder-icon').addEventListener('click', () => {
            markMedicineTaken(reminder.id);
        });
        
        list.appendChild(item);
    });
}

function toggleReminder(id, enabled) {
    const reminder = state.reminders.find(r => r.id === id);
    if (reminder) {
        reminder.enabled = enabled;
        saveToLocalStorage();
    }
}

function markMedicineTaken(id) {
    const reminder = state.reminders.find(r => r.id === id);
    if (reminder && !reminder.taken) {
        reminder.taken = true;
        state.medicinesTaken++;
        saveToLocalStorage();
        renderReminders();
        updateComplianceDisplay();
        speak(`Great job! ${reminder.name} marked as taken.`);
    }
}

function checkReminders() {
    const now = new Date();
    const currentTime = `${String(now.getHours()).padStart(2, '0')}:${String(now.getMinutes()).padStart(2, '0')}`;
    
    state.reminders.forEach(reminder => {
        if (reminder.enabled && !reminder.taken && reminder.time === currentTime) {
            // Trigger reminder
            showReminderNotification(reminder);
        }
    });
}

function showReminderNotification(reminder) {
    speak(`Time to take your ${reminder.name}!`);
    
    // Browser notification if supported
    if ('Notification' in window && Notification.permission === 'granted') {
        new Notification('Medicine Reminder', {
            body: `Time to take ${reminder.name}`,
            icon: '💊'
        });
    }
    
    alert(`⏰ Medicine Reminder\n\nTime to take: ${reminder.name}`);
}

// ==================== EMERGENCY HANDLING ====================
function openEmergencyModal() {
    elements.emergencyModal.classList.add('active');
}

function confirmEmergency() {
    // In a real app, this would send SMS to caregiver
    speak("I'm alerting your caregiver now. Help is on the way. Stay calm.");
    
    alert(`🚨 EMERGENCY ALERT\n\nSending alert to caregiver:\n${state.caregiverPhone}\n\nIn a real deployment, an SMS would be sent.`);
    
    closeAllModals();
    
    // Update risk score
    state.riskScore = 100;
    updateRiskDisplay();
}

function cancelEmergency() {
    speak("Okay, I'm glad you're alright. Let me know if you need anything.");
    closeAllModals();
}

// ==================== STATUS MODAL ====================
function openStatusModal() {
    elements.statusModal.classList.add('active');
    getRiskScore();
    updateEmotionDisplay();
    updateComplianceDisplay();
}

function updateRiskDisplay() {
    const score = state.riskScore;
    elements.riskScore.textContent = score;
    
    // Remove existing classes
    elements.riskCircle.classList.remove('medium', 'high');
    
    if (score < 40) {
        elements.riskStatus.textContent = 'LOW RISK';
        elements.riskStatus.style.color = '#4CAF50';
        elements.riskDescription.textContent = 'Everything looks good!';
    } else if (score < 70) {
        elements.riskCircle.classList.add('medium');
        elements.riskStatus.textContent = 'MEDIUM RISK';
        elements.riskStatus.style.color = '#FF9800';
        elements.riskDescription.textContent = 'Keep an eye on things';
    } else {
        elements.riskCircle.classList.add('high');
        elements.riskStatus.textContent = 'HIGH RISK';
        elements.riskStatus.style.color = '#F44336';
        elements.riskDescription.textContent = 'Caregiver has been notified';
    }
}

function updateEmotionDisplay() {
    document.getElementById('happyCount').textContent = state.emotions.happy;
    document.getElementById('neutralCount').textContent = state.emotions.neutral;
    document.getElementById('sadCount').textContent = state.emotions.sad;
    document.getElementById('distressedCount').textContent = state.emotions.distressed;
}

function updateEmotionHistory(emotion) {
    const emotionLower = emotion.toLowerCase();
    if (emotionLower in state.emotions) {
        state.emotions[emotionLower]++;
    } else {
        state.emotions.neutral++;
    }
    saveToLocalStorage();
}

function getMostRecentEmotion() {
    const emotions = state.emotions;
    const max = Math.max(emotions.happy, emotions.neutral, emotions.sad, emotions.distressed);
    
    if (max === emotions.distressed && emotions.distressed > 0) return 'DISTRESSED';
    if (max === emotions.sad && emotions.sad > 0) return 'SAD';
    if (max === emotions.happy && emotions.happy > 0) return 'HAPPY';
    return 'NEUTRAL';
}

function updateComplianceDisplay() {
    const percent = state.medicinesTotal > 0 
        ? Math.round((state.medicinesTaken / state.medicinesTotal) * 100) 
        : 100;
    
    const percentEl = document.getElementById('compliancePercent');
    const statsEl = document.getElementById('complianceStats');
    const progressEl = document.getElementById('complianceProgress');
    
    if (percentEl) percentEl.textContent = `${percent}%`;
    if (statsEl) statsEl.textContent = `${state.medicinesTaken} of ${state.medicinesTotal} taken today`;
    if (progressEl) progressEl.style.width = `${percent}%`;
}

// ==================== CAREGIVER SETTINGS ====================
function editCaregiverPhone() {
    const newPhone = prompt('Enter caregiver phone number:', state.caregiverPhone);
    if (newPhone && newPhone.trim()) {
        state.caregiverPhone = newPhone.trim();
        document.getElementById('caregiverPhone').textContent = state.caregiverPhone;
        saveToLocalStorage();
        speak('Caregiver phone number updated.');
    }
}

// ==================== UTILITY FUNCTIONS ====================
function setStatus(textKey, type, isRaw = false) {
    const t = TRANSLATIONS[state.currentLanguage];
    // If textKey is a translation key, use it; otherwise use the raw text
    elements.statusText.textContent = isRaw ? textKey : (t[textKey] || textKey);
    elements.statusDot.className = 'status-dot';
    
    if (type === 'listening') elements.statusDot.classList.add('listening');
    else if (type === 'processing') elements.statusDot.classList.add('processing');
    else if (type === 'error') elements.statusDot.classList.add('error');
}

function updateClock() {
    const now = new Date();
    const timeStr = now.toLocaleTimeString('en-US', { 
        hour: '2-digit', 
        minute: '2-digit',
        hour12: true 
    });
    const dateStr = now.toLocaleDateString('en-US', { 
        weekday: 'long', 
        month: 'long', 
        day: 'numeric' 
    });
    
    if (elements.timeValue) elements.timeValue.textContent = timeStr;
    if (elements.dateValue) elements.dateValue.textContent = dateStr;
}

function formatTime12Hour(time24) {
    const [hours, minutes] = time24.split(':');
    const h = parseInt(hours);
    const ampm = h >= 12 ? 'PM' : 'AM';
    const h12 = h % 12 || 12;
    return `${h12}:${minutes} ${ampm}`;
}

function closeAllModals() {
    document.querySelectorAll('.modal').forEach(modal => {
        modal.classList.remove('active');
    });
}

// ==================== LOCAL STORAGE ====================
function saveToLocalStorage() {
    const data = {
        reminders: state.reminders,
        emotions: state.emotions,
        riskScore: state.riskScore,
        medicinesTaken: state.medicinesTaken,
        medicinesTotal: state.medicinesTotal,
        caregiverPhone: state.caregiverPhone
    };
    localStorage.setItem('elderCompanion', JSON.stringify(data));
}

function loadFromLocalStorage() {
    const data = localStorage.getItem('elderCompanion');
    if (data) {
        const parsed = JSON.parse(data);
        state.reminders = parsed.reminders || [];
        state.emotions = parsed.emotions || state.emotions;
        state.riskScore = parsed.riskScore || 25;
        state.medicinesTaken = parsed.medicinesTaken || 0;
        state.medicinesTotal = parsed.medicinesTotal || state.reminders.length;
        state.caregiverPhone = parsed.caregiverPhone || CONFIG.CAREGIVER_PHONE;
        
        // Reset daily medicine tracking if new day
        const lastReset = localStorage.getItem('lastDailyReset');
        const today = new Date().toDateString();
        if (lastReset !== today) {
            state.medicinesTaken = 0;
            state.reminders.forEach(r => r.taken = false);
            localStorage.setItem('lastDailyReset', today);
            saveToLocalStorage();
        }
        
        updateComplianceDisplay();
        updateEmotionDisplay();
    }
    
    // Update caregiver phone display
    const phoneEl = document.getElementById('caregiverPhone');
    if (phoneEl) phoneEl.textContent = state.caregiverPhone;
}

// ==================== REQUEST NOTIFICATION PERMISSION ====================
if ('Notification' in window && Notification.permission === 'default') {
    Notification.requestPermission();
}
