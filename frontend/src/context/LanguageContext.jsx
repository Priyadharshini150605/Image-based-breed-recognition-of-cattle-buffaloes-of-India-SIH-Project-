import React, { createContext, useState, useContext } from 'react';

const LanguageContext = createContext();

export const LanguageProvider = ({ children }) => {
    const [language, setLanguage] = useState('en'); // en, hi, ta

    const toggleLanguage = (lang) => {
        setLanguage(lang);
    };

    const translations = {
        en: { home: "Home", breeds: "Breeds", records: "Records" },
        hi: { home: "घर", breeds: "नस्लें", records: "रिकॉर्ड" },
        ta: { home: "முகப்பு", breeds: "இனங்கள்", records: "பதிவுகள்" }
    };

    return (
        <LanguageContext.Provider value={{ language, setLanguage, t: translations[language] }}>
            {children}
        </LanguageContext.Provider>
    );
};

export const useLanguage = () => useContext(LanguageContext);
