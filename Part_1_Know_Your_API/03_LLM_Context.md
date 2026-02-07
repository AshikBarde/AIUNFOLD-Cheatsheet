# 04. LLMs, Context, and "Memory" 🧠

When you talk to an AI (like ChatGPT or Gemini), it doesn't actually "remember" you deeply. It just looks at the **Current Conversation**.
This limited memory is called the **Context Window**.

## 🪣 The Bucket Analogy

Imagine a bucket.
*   **Water Drops = Tokens** (Words/parts of words).
*   **The Bucket Size = Context Limit** (e.g., 8k, 32k, 128k tokens).

![Context Window Diagram](../assets/llm_context.png)

### The 3 Layers of the Bucket
1.  **System Prompt (The Foundation)**:
    *   This sits at the bottom. It *never* leaves.
    *   Example: *"You are a helpful coding assistant for students."*
    *   *Why?* If this falls out, the AI forgets who it is!
2.  **Conversation History (The Water)**:
    *   Your chats: *"Hi"*, *"Explain Python"*, *"Thanks"*.
    *   As you chat, the water level rises.
3.  **The Overflow (Forgetting)**:
    *   When the bucket is full, if you pour more water (talk more), the **oldest water spills out**.
    *   This is why AI forgets what you said 20 minutes ago in a long chat.

## 🤖 System Prompts
A System Prompt is a "Hidden Instruction" sent to the API *before* the user says hello.
*   **Weak Prompt**: "Help the user."
*   **Strong Prompt**: "You are a physics teacher. Explain everything using football analogies. Keep answers under 50 words."

---
**Congratulations!** You have completed Part 1.
Ready to find some APIs to play with? Go to **[Part 2: API Inventory](../Part_2_API_Inventory/README.md)**.
