# 书店 Root 管理端（`root/root`）

## 账号说明

- **Root**：唯一管理员，**已关闭自助注册**；手机号与密码由后端 `ROOT_ADMIN_PHONE` / `ROOT_ADMIN_PASSWORD`（或 `.env`）配置，默认与 `backend/init_databases.py` 一致：`13800138000` / `admin123`。
- **商家（Business）**：仅在 Root 登录后，在「商家管理」中**创建 / 编辑 / 删除**；商家端不再提供注册入口。
- **图书数据**：API 使用 **`bookstore_business`** 库；商家导入与编辑的书本会出现在读者端 `-` 目录的展示页（轮询刷新）。

---

# latest

This template should help get you started developing with Vue 3 in Vite.

## Recommended IDE Setup

[VS Code](https://code.visualstudio.com/) + [Vue (Official)](https://marketplace.visualstudio.com/items?itemName=Vue.volar) (and disable Vetur).

## Recommended Browser Setup

- Chromium-based browsers (Chrome, Edge, Brave, etc.):
  - [Vue.js devtools](https://chromewebstore.google.com/detail/vuejs-devtools/nhdogjmejiglipccpnnnanhbledajbpd)
  - [Turn on Custom Object Formatter in Chrome DevTools](http://bit.ly/object-formatters)
- Firefox:
  - [Vue.js devtools](https://addons.mozilla.org/en-US/firefox/addon/vue-js-devtools/)
  - [Turn on Custom Object Formatter in Firefox DevTools](https://fxdx.dev/firefox-devtools-custom-object-formatters/)

## Type Support for `.vue` Imports in TS

TypeScript cannot handle type information for `.vue` imports by default, so we replace the `tsc` CLI with `vue-tsc` for type checking. In editors, we need [Volar](https://marketplace.visualstudio.com/items?itemName=Vue.volar) to make the TypeScript language service aware of `.vue` types.

## Customize configuration

See [Vite Configuration Reference](https://vite.dev/config/).

## Project Setup

```sh
npm install
```

### Compile and Hot-Reload for Development

```sh
npm run dev
```

### Type-Check, Compile and Minify for Production

```sh
npm run build
```
