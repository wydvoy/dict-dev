# Shared state and multi-user

**Use when** more than one person, device or agent sees or changes the same thing: multiplayer, collaboration, sync, chat, booking, fleets.
**Dictionary:** game-development/multiplayer-netcode, databases-data/transactions-isolation, databases-data/scaling-distribution, programming-languages/concurrency-models, media-streaming/realtime-communication

## Thin and built out

| | Thin version | Built-out version |
|---|---|---|
| Truth | Last write wins by accident | One named owner per piece of state, and a conflict rule people can predict |
| Delay | Others' changes jump in | Local prediction, smooth correction and interpolation of remote changes |
| Absence | Assumes everyone is online | Joining late, dropping out, returning after a week, two devices at once |
| Presence | A user list | What others are doing right now, shown without getting in the way |
| Scale | Everyone gets everything | Each client gets what is relevant to it, within a bandwidth budget |
| Trust | Clients are believed | The server decides, and limits what a hostile client can learn or do |

## Practices

- For each piece of state, write who may change it, who decides in a conflict, how old a copy may be and who can see it.
- Remove sharing before adding locks. Give each person or device its own record and merge when reading.
- Choose the consistency level per operation. Money and seat booking need more than cursor positions do.
- Make every message safe to receive twice, late and out of order.
- Design the social side with the same care: invitations, roles, handover, what happens to shared work when someone leaves.
- Define behaviour at 50, 150 and 400 ms delay and at 5 percent packet loss.
- Judge every hit by what the player saw when they acted, and measure how far the host's picture is from theirs. Test as a guest, because the host never feels the delay.
- The countdown starts when everybody has loaded. If the host leaves, somebody takes over, and a dropped player can come back.

## Same problem in other fields

- Rollback netcode: apply your own edit at once, replay it when an earlier edit arrives. Collaborative editors do the same.
- Lag compensation: judge an auction bid or a booking by what the person saw when they clicked.
- Interest management: notification rules and feed ranking.
- Air traffic control: explicit handover of responsibility between sectors, never two owners and never none.

## Settle by prototype

The conflict model. Let two people edit the same object with 300 ms of added delay and watch what surprises them.

## Proof

- A test that applies random operations from several clients in random order and checks that all of them end in the same state.
- A recording of two clients side by side under added delay and loss.
- A list of what a modified client was able to do, ideally nothing.
