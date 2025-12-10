module.exports = {
  extends: [require.resolve('@docusaurus/eslint-plugin/recommended')],
  parserOptions: {
    ecmaVersion: 2018,
    sourceType: 'module',
  },
  rules: {
    'no-unused-vars': 'warn',
  },
};