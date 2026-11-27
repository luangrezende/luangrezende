### Luan Gomes

Software engineer from Brazil with more than nine years of experience. I build all kinds of things, from professional tools to projects for my own hobbies.

Most of my work is backend in C# and .NET (APIs, AWS Lambda, SignalR, and the React front ends on top), and that code is private. What you see here is what I build on my own time, and lately a lot of it puts an AI assistant to work on a real setup: a sim racing rig, a Home Assistant dashboard, an OBS stream. I'm a big sim racing fan, so much of it ends up in my rig.

Start here:

- [simrig-mcp](https://github.com/luangrezende/simrig-mcp): MCP servers that let an AI assistant tune a sim racing rig on Windows (Assetto Corsa, CSP, Content Manager, Pimax VR, SimHub haptics), with a backup and undo for every change. For sim racers who use Claude or another MCP client. On PyPI and in the official MCP registry. It came with a [guide to eye-tracked foveated rendering in Assetto Corsa](https://github.com/luangrezende/simrig-mcp/blob/main/docs/assetto-corsa-csp-openxr-eye-tracked-vrs.md) that I couldn't find written anywhere else, and one on [tuning SimHub haptics](https://github.com/luangrezende/simrig-mcp/blob/main/docs/simhub-haptics-one-event-one-owner.md).
- [claude-code-ha](https://github.com/luangrezende/claude-code-ha): what your Claude Code sessions are doing, on a Home Assistant dashboard (mine runs on an Echo Show): who's working, who's waiting for you, today's totals. Local logs only, no credentials.
- [obs-ndi-tools](https://github.com/luangrezende/obs-ndi-tools): small OBS helpers for webcam and NDI setups: restart a frozen source, measure audio/video lag with a clap test, and a tiny obs-websocket CLI.
- [neural-network-circuit-game](https://github.com/luangrezende/neural-network-circuit-game): cars that learn a racetrack through a genetic algorithm, no backprop. Draw your own track; there's a Windows build in the releases.

These four are the ones I maintain. Bug reports and ideas go in each repo's issues.

Smaller things you can try in the browser: [piano-js](https://luangrezende.github.io/piano-js/) (a piano that plays songs from JSON sheets), [dungeon-scape-lua](https://luangrezende.github.io/dungeon-scape-lua/) (a TIC-80 dungeon crawler, started in 2018 and later rewritten with five levels and a boss fight) and a [SignalR chat room with multiplayer games](https://dotnet-signalr-chat-game-concept-develop.up.railway.app/) ([code](https://github.com/luangrezende/dotnet-signalr-chat-game-concept)).

AI experiments I keep around but don't actively maintain: [neuro-bird](https://github.com/luangrezende/neuro-bird) (Flappy Bird learned through NEAT), [pool-monitoring-ai-python](https://github.com/luangrezende/pool-monitoring-ai-python) (YOLO watching a swimming pool) and [face-recognition](https://github.com/luangrezende/face-recognition) (webcam recognition with OpenCV and FAISS).

On the .NET side: [arithmetic-calculator](https://github.com/luangrezende/arithmetic-calculator-operation-api), two .NET 8 Lambda services ([users/JWT](https://github.com/luangrezende/arithmetic-calculator-user-api) and operations) with a [React client](https://github.com/luangrezende/arithmetic-calculator-ui), and [fruit-recognition-net-ml](https://github.com/luangrezende/fruit-recognition-net-ml), transfer learning with ML.NET.

I also wrote a [tutorial on Medium](https://medium.com/@luangrezende/como-criar-uma-api-rest-com-net-core-3-0-e-entity-framework-core-em-15-minutos-cc36e7ca6f2b) (in Portuguese) on building a REST API with .NET Core and EF Core.
