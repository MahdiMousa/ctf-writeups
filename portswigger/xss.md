# PortSwigger Web Security Academy: Cross-Site Scripting (XSS)

---

## Lab: Reflected XSS into HTML context with nothing encoded
**Goal:** Call `alert()`.

The search term is echoed into the page as-is. **Payload** in the search box:
```html
<script>alert(1)</script>
```
**Why it works:** the input is placed straight into HTML, so the browser runs it as a script.

## Lab: Stored XSS into HTML context with nothing encoded
**Goal:** Call `alert()` when the blog post is viewed.

**Payload** in a comment body:
```html
<script>alert(1)</script>
```
**Why it's worse:** the payload is saved in the database and runs for every visitor, not just one victim with a crafted link.

## Lab: DOM XSS in document.write sink using source location.search
**Goal:** Call `alert()`.

Page JavaScript does roughly:
```js
document.write('<img src="/resources/images/tracker.gif?searchTerms=' + query + '">');
```
**Payload** (search term):
```
"><svg onload=alert(1)>
```
`">` closes the `src` attribute and the `<img>` tag; the new `<svg>` runs its `onload`.

**Learned:** DOM XSS happens entirely in the browser: a *source* (`location.search`) flows into a *sink* (`document.write`).

## Lab: DOM XSS in innerHTML sink using source location.search
**Goal:** Call `alert()`.

`innerHTML` doesn't run `<script>` tags, so use an event handler:
```html
<img src=1 onerror=alert(1)>
```

## Lab: Reflected XSS into attribute with angle brackets HTML-encoded
**Goal:** Call `alert()`.

`<` and `>` are encoded, but quotes aren't. The input lands inside `value="..."`:
```
" autofocus onfocus=alert(1) x="
```
Break out of the attribute and add a new event-handler attribute.

---

## Takeaways
- Identify the **context** first (HTML body, attribute, JavaScript string, URL); the payload depends on it.
- **Fixes:** encode output for its context; use `textContent` instead of `innerHTML`; add a Content Security Policy; use `HttpOnly` cookies so stolen scripts can't read sessions.
