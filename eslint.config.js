import js from '@eslint/js';
import globals from 'globals';

export default [
  { ignores: ['dist/', 'cretace-noir-pack/', 'test-results/', 'playwright-report/'] },
  js.configs.recommended,
  {
    languageOptions: { ecmaVersion: 'latest', sourceType: 'module' },
    rules: { 'no-console': 'error' },
  },
  {
    files: ['*.config.js', 'outils/**/*.js', 'tests/**/*.js'],
    languageOptions: { globals: globals.node },
  },
  {
    files: ['src/**/*.js'],
    languageOptions: { globals: globals.browser },
  },
  {
    // Moteur pur : aucune dépendance au navigateur, à l'heure ni à Math.random.
    files: ['src/moteur/**/*.js'],
    rules: {
      'no-restricted-globals': ['error', 'document', 'window', 'localStorage', 'Date'],
      'no-restricted-properties': ['error', { object: 'Math', property: 'random' }],
    },
  },
];
