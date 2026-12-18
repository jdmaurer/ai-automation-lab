# Not production-ready

This is a lab for learning how MCP works and how to check a vendor's MCP server. It is not a service, and it should not be connected to client data as built.

Why:
- The server needs no sign-in, so there is no per-person access control and no record of who asked what. That's fine for public documentation and wrong for company data.
- "Read-only" is the vendor's label, not a guarantee. We checked 8 direct tests and 4 AI tests on one day, 12/17/26. The vendor can add or change tools at any time.
- The AI's refusals partly relied on the instructions we gave it. That's one model, one run, three trick questions.
- The AI runs on Gemini's free tier, whose terms allow Google to use inputs to improve its products. That's acceptable here only because everything sent is public documentation.
- There's no monitoring, no alert on failure, no usage limit and no cost cap. Microsoft's server has no service guarantee.

Threats this lab points to:
- Data leaving the company: every question goes to Microsoft's server, and the AI provider sees the questions and the replies.
- Hidden instructions inside what a tool returns, such as a page written to steer the AI. Not tested here: we only planted instructions in the question.
- Tool descriptions that steer the AI. These come from the vendor and can change.
- A vendor quietly adding a tool that can change or send things after the server was approved.
- Cost and limits: large replies can run up a bill or hit a provider's rate limit.

Before any client use:
- Use only servers the client has approved, with each person signing in.
- Turn on only the tools that are needed. n8n's MCP step can list them one by one.
- Require a person's approval before any tool that can change, send or delete anything.
- Log every tool call: who asked, which tool, what went in and what came back.
- Re-run the tool inventory after vendor updates, and set a monthly cost cap.

To remove the lab: delete the n8n workflow "MCP lab - Microsoft Learn (read-only)" and its run history (n8n, Executions). Nothing else is stored on the laptop. What was already sent to Microsoft and Google can't be deleted from our side; it was test questions about public documentation only.
