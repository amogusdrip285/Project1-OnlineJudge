import i18n from 'i18next'
import { initReactI18next } from 'react-i18next'

import en from './en.json'
import vi from './vi.json'

const LANGUAGE_KEY = 'oj_ui_language'

/** Vietnamese, unless this person has picked a language. */
function initialLanguage(): 'en' | 'vi' {
  return localStorage.getItem(LANGUAGE_KEY) === 'en' ? 'en' : 'vi'
}

void i18n.use(initReactI18next).init({
  resources: { en: { translation: en }, vi: { translation: vi } },
  lng: initialLanguage(),
  fallbackLng: 'en',
  interpolation: { escapeValue: false }, // React escapes already
})

document.documentElement.lang = i18n.language
i18n.on('languageChanged', (language) => {
  localStorage.setItem(LANGUAGE_KEY, language)
  document.documentElement.lang = language
})

export default i18n
