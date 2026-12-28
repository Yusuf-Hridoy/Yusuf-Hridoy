# Hi, I am Yusuf

**Software QA Engineer in Dhaka, Bangladesh.** I build Playwright suites that block bad merges, and I test LLM chatbots and AI agents for wrong answers and false claims. 3+ years across SaaS, fintech and telecom.

Open to QA automation, SDET and AI quality roles, with relocation or remote. I also plan to do master's research in AI evaluation.

[Portfolio](https://yusufahmedd.netlify.app/) · [LinkedIn](https://www.linkedin.com/in/md-yusuf-ahmed/) · [Email](mailto:yusufahmed.sdet@gmail.com) · [CV](https://yusufahmedd.netlify.app/md-yusuf-ahmed-resume.pdf)

## Three things my tests caught

**An AI agent that said it did something it never did.**
[AgentQA](https://github.com/Yusuf-Hridoy/AgentQA) checks what an agent really did, not what it says. It caught a cloud model reporting a ticket it never made, and a small model obeying a hidden note in 3 of 3 runs. [See the findings](https://yusuf-hridoy.github.io/AgentQA/) · Python, LangGraph, LLM-as-judge

**5 of 5 planted bugs.**
A green test run does not prove the tests can catch bugs. In my [Playwright project](https://github.com/Yusuf-Hridoy/Playwright-Project) I switch on the practice app's own bugs to prove the suite fails when it should. 133 tests, 50 of 50 requirements covered, main journeys in Chromium, Firefox and WebKit. · Playwright, TypeScript, GitHub Actions

**Generated API tests that check fields that do not exist.**
[APITrek](https://github.com/Yusuf-Hridoy/apitrek) writes API tests, then checks each one against the real response before keeping it. It also gives an endpoint coverage score and an OWASP API security scan. [Open the live workspace](https://apitrek.onrender.com/) · Python, FastAPI, pytest

## More AI testing work

- [RAG evaluation with Ragas](https://github.com/Yusuf-Hridoy/istqb-rag-eval): a chatbot that answers only from the ISTQB syllabus, scored on a hand-reviewed question set.
- [LLM evaluation with DeepEval](https://github.com/Yusuf-Hridoy/Deepeval_Learn_Project): 40 tests for a RAG shopping assistant, covering relevancy and faithfulness.
- [Mobile automation with Appium](https://github.com/Yusuf-Hridoy/appium-python-mobile-automation): Python and Pytest tests with page objects on a demo shopping app.

## Research interests

- Testing and evaluation of LLM applications, such as RAG assistants and tool-using AI agents
- Detecting unsupported answers and flaky behaviour in AI systems
- Knowledge-grounded checking of AI outputs
- Combining LLM-as-judge with plain-code checks for more reliable evaluation

## Tools I use

- **Test automation:** Playwright, Cypress, Selenium, Appium, GitHub Actions
- **AI quality:** LLM-as-judge, DeepEval, Ragas, LangGraph, Claude Code
- **API and data:** Postman, k6, SQL, PostgreSQL
- **Languages:** JavaScript, TypeScript, Python

## Certificates

- [Build with Retrieval-Augmented Generation](https://oaiacademy.credential.net/016871fa-be51-4e9f-a94a-4be1ea5c5d8e), OpenAI Academy
- [Cybersecurity Fundamentals Associate](https://learn.opswatacademy.com/certificate/XFZxsxX2OQ), OPSWAT Academy
- Introduction to Model Context Protocol, Anthropic
