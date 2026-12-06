# ninocod — mechanics brief (from Deep-mode study of codenames.game public client, local use only)

## What the original client shows (read-only study of public JS chunks)
- Framework: boardgame.io game engine, state synced over socket.io websocket transport; the server is authoritative (words + key generated server-side, clients send moves).
- Lobby phase: players connect to a room, claim a team + role, spectators exist; phases: lobby → game → gameover.
- Two modes: "cno2" classic (teams red/blue, each with spymasters + operatives) and "cnduet" (co-op duet with shared sides and timer tokens).
- Turn state: activeTeam + activeRole rotate; spymaster move = giveClue(word, count); operative move = guessCard; canEndGuessing flag = operatives may stop voluntarily.
- Board state: cards have color + location (grid vs covered); remainingCards tracked per team; lastClue stored.
- End conditions seen in client: a team finishes its cards; isAssassinLoss (assassin card loses the game for the guessing team); gameoverReason can be "time"; a sudden-death state exists.
- Card mix (9/8/7/1 for 25 cards, starting team gets 9) is standard rules knowledge; distribution itself is generated server-side and not in the client.

## What ninocod implements (original code, original name, original word lists)
- Classic two-team mode only (no duet, no timers): 5x5 grid, 9/8/7/1 mix, random start team.
- Rooms + sync locally: room code, lobby with nickname + team/role seats; host tab is authoritative (the "server"); tabs sync via BroadcastChannel (no network, no server).
- Turn cycle: spymaster gives clue (word + 1-9), operatives guess up to count+1 cards, may stop early; own card continues, opponent/neutral passes turn, assassin loses, zero remaining wins.
- Languages: English and Arabic (RTL layout, Cairo font, original Egyptian/MSA word list written for this project).
- Local only: no publishing, no hosting, no sharing.
