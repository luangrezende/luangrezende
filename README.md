### Luan Gomes

Backend developer from Brazil, writing code professionally since 2016. I mostly write C# and .NET: APIs, AWS Lambda services, real-time features with SignalR, and the React front ends that sit on top of them.

The code from my job is private, so what you see here is what I build on my own time, and I only started putting it on GitHub regularly around 2022. Lately that means small AI experiments, like cars that learn a racetrack through evolution, a bot that plays Flappy Bird, and YOLO watching a swimming pool. I'm also a big sim racing fan, so some of it ends up in my rig.

A few I'd start with:

- [simrig-mcp](https://github.com/luangrezende/simrig-mcp): MCP servers that let an AI assistant tune a sim racing rig (Assetto Corsa, CSP, Content Manager, Pimax VR, SimHub haptics) with a backup and undo for every change. It came with a [guide to eye-tracked foveated rendering in Assetto Corsa](https://github.com/luangrezende/simrig-mcp/blob/main/docs/assetto-corsa-csp-openxr-eye-tracked-vrs.md) that I couldn't find written anywhere else, and one on [tuning SimHub haptics](https://github.com/luangrezende/simrig-mcp/blob/main/docs/simhub-haptics-one-event-one-owner.md).
- [claude-code-ha](https://github.com/luangrezende/claude-code-ha): what my Claude Code sessions are doing, on a Home Assistant dashboard (mine runs on an Echo Show): who's working, who's waiting for me, today's totals.
- [obs-ndi-tools](https://github.com/luangrezende/obs-ndi-tools): small OBS helpers from my NDI webcam setup: restart a frozen source and measure audio/video lag with a clap test.
- [arithmetic-calculator](https://github.com/luangrezende/arithmetic-calculator-operation-api): two .NET 8 Lambda services (users/JWT and operations) and a [React client](https://github.com/luangrezende/arithmetic-calculator-ui). The user service is [here](https://github.com/luangrezende/arithmetic-calculator-user-api).
- [dotnet-signalr-chat-game-concept](https://github.com/luangrezende/dotnet-signalr-chat-game-concept): a chat room and a couple of multiplayer games over SignalR, no front-end framework. You can [play it](https://dotnet-signalr-chat-game-concept-develop.up.railway.app/).
- [neural-network-circuit-game](https://github.com/luangrezende/neural-network-circuit-game): a genetic algorithm with no backprop. You can draw your own track, and there's a Windows build in the releases.
- [fruit-recognition-net-ml](https://github.com/luangrezende/fruit-recognition-net-ml): transfer learning with ML.NET on fruit photos.
- [piano-js](https://github.com/luangrezende/piano-js): a browser piano that plays songs from JSON sheets. [Try it](https://luangrezende.github.io/piano-js/).
- [dungeon-scape-lua](https://github.com/luangrezende/dungeon-scape-lua): a small dungeon crawler in Lua for the TIC-80 fantasy console. Started in 2018, later rewritten with five levels, a sword, smarter goblins and a boss fight. [Play it](https://luangrezende.github.io/dungeon-scape-lua/).

Stack I use day to day: C#, .NET, ASP.NET Core, EF Core, SQL Server, MySQL, AWS, Docker, GitHub Actions, React, TypeScript, Python.

I also wrote a [tutorial on Medium](https://medium.com/@luangrezende/como-criar-uma-api-rest-com-net-core-3-0-e-entity-framework-core-em-15-minutos-cc36e7ca6f2b) (in Portuguese) on building a REST API with .NET Core and EF Core.
