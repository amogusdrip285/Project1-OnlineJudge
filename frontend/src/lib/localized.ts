import { useTranslation } from 'react-i18next'

import { TAGS_VI } from './tags'

/** Picks the Vietnamese version of a text from the server when the interface is in Vietnamese and
 *  a translation exists. */
export function useLocalized() {
  const vietnamese = useTranslation().i18n.language === 'vi'
  return {
    pick: (text: string, textVi: string) => (vietnamese && textVi ? textVi : text),
    tagName: (tag: string) => (vietnamese && TAGS_VI[tag]) || tag.replaceAll('-', ' '),
  }
}
