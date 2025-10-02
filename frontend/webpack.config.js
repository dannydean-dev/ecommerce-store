"use strict";

const path = require("path");
const autoprefixer = require("autoprefixer");
const miniCssExtractPlugin = require("mini-css-extract-plugin");
const glob = require("glob");

const getAllEntryPoints = () => {
    const entryPoints = {
        main: path.join(__dirname, "src/main.js"),
    };

    const jsFiles = glob.sync(path.join(__dirname, "js/*.js"));
    jsFiles.forEach((file) => {
        const entryName = path.basename(file, path.extname(file));
        entryPoints[entryName] = file;
    });

    console.log(entryPoints);

    return entryPoints;
};

module.exports = {
    mode: "development",
    entry: getAllEntryPoints(),
    output: {
        filename: "[name].js",
        path: path.resolve(__dirname, "../backend/static"),
        clean: true,
    },
    plugins: [
        new miniCssExtractPlugin({
            filename: "css/[name].css",
        }),
    ],
    module: {
        rules: [
            {
                test: /\.(scss|css)$/,
                use: [
                    {
                        // Extract css into a separate file
                        loader: miniCssExtractPlugin.loader,
                    },
                    {
                        // Interprets `@import` and `url()` like `import/require()` and will resolve them
                        loader: "css-loader",
                    },
                    {
                        // Loader for webpack to process CSS with PostCSS
                        loader: "postcss-loader",
                        options: {
                            postcssOptions: {
                                plugins: [
                                    require("tailwindcss"),
                                    autoprefixer,
                                ],
                            },
                        },
                    },
                    {
                        // Loads a SASS/SCSS file and compiles it to CSS
                        loader: "sass-loader",
                    },
                ],
            },
            {
                test: /\.js$/,
                exclude: /node_modules/,
                use: {
                    loader: "babel-loader",
                    options: {
                        presets: ["@babel/preset-env"],
                    },
                },
            },
        ],
    },
    resolve: {
        extensions: [".js", ".jsx"],
        alias: {
            "@": path.resolve(__dirname, "src"),
        },
    },
};
