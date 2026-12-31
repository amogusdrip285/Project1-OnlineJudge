import type { Language } from '../api/types'

interface LanguageInfo {
  label: string
  monaco: string
  starter: string
}

export const LANGUAGES: Record<Language, LanguageInfo> = {
  cpp17: {
    label: 'C++17',
    monaco: 'cpp',
    starter: `#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    return 0;
}
`,
  },
  python3: {
    label: 'Python 3',
    monaco: 'python',
    starter: 'import sys\n\ninput = sys.stdin.readline\n',
  },
  c11: {
    label: 'C11',
    monaco: 'c',
    starter: `#include <stdio.h>

int main(void) {

    return 0;
}
`,
  },
  java17: {
    label: 'Java 17',
    monaco: 'java',
    starter: `import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);

    }
}
`,
  },
}

export const languageLabel = (language: string) =>
  LANGUAGES[language as Language]?.label ?? language

const LANGUAGE_KEY = 'oj_language'

export function preferredLanguage(allowed: Language[]): Language {
  const saved = localStorage.getItem(LANGUAGE_KEY) as Language | null
  return saved && allowed.includes(saved) ? saved : (allowed[0] ?? 'cpp17')
}

export const savePreferredLanguage = (language: Language) =>
  localStorage.setItem(LANGUAGE_KEY, language)
