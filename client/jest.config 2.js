/** @type {import('ts-jest').JestConfigWithTsJest} */
module.exports = {
  preset: '@vue/cli-plugin-unit-jest',
  testEnvironment: 'node',

  
  transform: {
    '^.+\\.vue$': 'vue3-jest',
  },
  moduleFileExtensions: ['json', 'js', 'jsx', 'ts', 'tsx', 'vue']
};
