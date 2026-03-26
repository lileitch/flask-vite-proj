// gulpfile.js
const { src, dest, series, parallel, watch } = require('gulp');
const { exec }     = require('child_process');
const sass         = require('gulp-sass')(require('sass'));
const cleanCSS     = require('gulp-clean-css');
const sourcemaps   = require('gulp-sourcemaps');
const browserSync  = require('browser-sync').create();

// Paths
const paths = {
  scss: 'src/scss/**/*.scss',
  cssDest: 'src/src'
};

// Compile SCSS -> CSS, minify, with sourcemaps
function styles() {
  return src(paths.scss)
    .pipe(sourcemaps.init())
    .pipe(sass().on('error', sass.logError))
    .pipe(cleanCSS())
    .pipe(sourcemaps.write('.'))
    .pipe(dest(paths.cssDest))
    .pipe(browserSync.stream());  // inject CSS without full reload
}

// BrowserSync: proxy Flask server (assumes `flask run` on 127.0.0.1:5000)
function serve() {
  browserSync.init({
    proxy: 'http://127.0.0.1:8080',  // your Flask dev server
    port: 3000,                      // browser-sync port
    open: false
  });

  watch(paths.scss, styles).on('change', browserSync.reload);
  watch('app/templates/**/*.html').on('change', browserSync.reload);
  watch('app/**/*.py').on('change', browserSync.reload);
}

// Run Vite build via npm script
function viteBuild(done) {
  exec('npm run build', { cwd: './src' }, (err, stdout, stderr) => {
   console.log(stdout);
   console.error(stderr);
   done(err);
  });
}

// Watch all Vite/VueJS source files and trigger Vite build on changes
function watchSrc() {
  watch('src/src/**/*', viteBuild); // run build on any change under src
}

// Simple build task
const build = series(
  parallel(styles, viteBuild)
);

exports.styles = styles;
exports.build = build;
exports.default = series(build, serve, watchSrc);
