# API Generation

Use this reference when the generated page or modal also needs a new API module under `src/api`.

## Local Discovery

Before generating a new API module, inspect one existing `src/api/**/index.js` file in the current workspace if available. Follow its request wrapper, export style, and comment style.

If no strong local example exists, use the bundled [../assets/api-index-template.js](../assets/api-index-template.js).

## Output Location

- create the feature folder under `src/api` if it does not exist
- place the file at `src/api/<feature>/index.js` by default
- if nearby references clearly use a grouped API path such as `src/api/<domain>/<feature>/index.js`, follow the local grouping rule instead

## Request Style

Common patterns in this project family:

- `axios.request({ url, method, data })`
- `axios.request({ url, method, params })`

Default rules:

- use `data` for create or update POST requests unless the current workspace consistently prefers `params`
- use `params` for GET requests
- keep method casing in uppercase inside the config object
