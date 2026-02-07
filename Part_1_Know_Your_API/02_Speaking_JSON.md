# 02. Speaking JSON (JavaScript Object Notation)

If the **API** is the waiter, **JSON** is the **Food** on the plate (or the Language of the menu).
It stands for **J**ava**S**cript **O**bject **N**otation, but it's used by Python, Go, Java, and almost everything else.

## 📦 What does it look like?
It looks like a Python `Dictionary` or a Javascript `Object`.
It's just **Key: Value** pairs wrapped in curly braces `{}`.

```json
{
  "name": "Pikachu",
  "type": "Electric",
  "level": 25,
  "moves": ["Thunderbolt", "Quick Attack"],
  "stats": {
    "hp": 55,
    "attack": 40
  },
  "is_cute": true
}
```

## 🕵️ How to read it
1.  **Strings**: Tekxt inside quotes (`"Pikachu"`).
2.  **Numbers**: Just numbers (`25`).
3.  **Booleans**: `true` or `false` (Lower case in JSON!).
4.  **Arrays (Lists)**: Items inside square brackets `[]` (like `["Thunderbolt"]`).
5.  **Objects (Nested)**: You can have dictionaries inside dictionaries (like `stats`).

## ⚠️ Common Pitfalls for Students
*   **Quotes**: In JSON, Keys MUST generally have double quotes `"key"`. Python allows `'key'`, but JSON is strict. `{'name': 'Ash'}` is invalid JSON! It must be `{"name": "Ash"}`.
*   **Booleans**: Python uses `True`, JSON uses `true`. Small difference, big syntax error.
*   **Trailing Commas**: In Python, `[1, 2,]` is fine. In JSON, the last item MUST NOT have a comma. `[1, 2]` is correct.

---
**Next Step**: Enough theory. Let's practice with a fake bank server. Go to **[The Mock Server Sandbox](./03_Mock_Server/README.md)**.
