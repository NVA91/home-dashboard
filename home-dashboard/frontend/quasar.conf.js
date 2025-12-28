module.exports = function (ctx) {
  return {
    boot: [],
    css: ['app.scss'],
    extras: ['roboto-font', 'material-icons'],
    build: {
      target: {
        browser: ['es2019', 'edge88', 'firefox78', 'chrome87', 'safari13.1'],
        node: 'node16'
      },
      vueRouterMode: 'history'
    },
    devServer: {
      open: true
    },
    framework: {
      config: {
        dark: 'auto'
      },
      plugins: []
    },
    pwa: {
      workboxMode: 'generateDependencies',
      manifest: {
        name: 'Home Dashboard',
        short_name: 'Dashboard',
        description: 'Mobile First Home Dashboard',
        display: 'standalone',
        orientation: 'portrait',
        background_color: '#ffffff',
        theme_color: '#027be3',
        icons: []
      }
    }
  }
}
