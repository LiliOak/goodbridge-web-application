module.exports = {
  preset: '@vue/cli-plugin-unit-jest',
  moduleNameMapper: {"\\.(css|less|scss)$": "identity-obj-proxy"},
  transformIgnorePatterns: ["node_modules/(?!axios)"],
};
