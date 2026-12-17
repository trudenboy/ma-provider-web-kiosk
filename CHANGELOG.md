# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.3.1] - 2026-12-17

### Fixed

- URL builder links now preserve the browser's protocol and port behind a reverse proxy.

## [1.3.0] - 2026-12-15

### Changed

- Migrated `WebKioskPlayer` to Music Assistant 2.11 `PlayerProtocol` and `WebKioskSendspinBridgeManager` to `SendspinBridgeManagerBase`.
- Aligned `pyproject.toml` runtime dependency `segno==1.6.6` with `provider/manifest.json` and dropped the server-managed `tier` field from the manifest.
- Enabled Community Catalog validation (`catalog.yml`) and retired upstream server-sync workflows.

## [1.2.0] - 2026-11-05

### Added

- Read-only display screens at `/view`: show any Music Assistant player's artwork, progress, lyrics, queue and Party QR without registering a new player or needing a Music Assistant token. Use `player=<id>` or `party=1`.
- Queue updates in display mode are pushed over the kiosk connection, including guest and boost badges, instead of polling the Music Assistant API.
- URL profiles `tv`, `wall` and `guest`, a fullscreen lock, and a web app manifest for kiosk provisioning.
- Optional iframe embedding for display pages in a Home Assistant dashboard, limited to exact origins in `frame_ancestors`.

### Changed

- The queue display on a player page now uses the pushed snapshot when display mode is enabled; a token is still required when it is off.

### Security

- Display mode is off by default. Iframe embedding stays disabled by default and only display pages can be framed; the builder, login page and player pages keep `X-Frame-Options: DENY`.

## [1.1.3] - 2026-10-29

### Fixed

- Falling back from Sendspin to HTML5 while the kiosk is a sync follower now detaches it through the players controller, so a captured group keeps its own membership handling and the leader keeps playing.

## [1.1.2] - 2026-10-29

### Fixed

- Sendspin playback keeps following the stream after a seek: the progress display and the software volume continue to follow the synchronized stream instead of the silent HTML5 element, and the volume no longer jumps to 100% when the stream restarts.

## [1.1.1] - 2026-10-29

### Changed

- The Party guest QR is now opt-in and off by default. The QR contains a guest login and the kiosk port has no authentication, so enable **Show the Party guest QR** only when that port is limited to a trusted network.
- The Sendspin browser bundle now ships with its entry-point source, build script and locked npm dependencies, so it can be reviewed and rebuilt from the provider tree alone.

### Security

- The kiosk's Music Assistant API proxy now forwards only the commands the player page uses. Other commands, including login, are refused instead of being re-exposed on the kiosk port.
- The Party caption and QR routes answer nothing until the provider setting enables them.

## [1.1.0] - 2026-10-17

### Changed

- HTML5 kiosks play the queue as one continuous stream, as Music Assistant chooses for them. Crossfade and audio overlays now apply, and queue order, repeat and edits are handled by Music Assistant itself. The title, artwork, progress, lyrics and visualizer follow each track change within about two seconds.
- A page that connects while the queue is playing starts at the queue's current track and position.

### Fixed

- Dragging the progress slider to the end of a track, or skipping forward near its end, no longer seeks past the audio. The last two seconds play and the queue moves on.
- A stopped kiosk shows 0:00 instead of the position where its stream ended.

## [1.0.44] - 2026-10-17

### Fixed

- A page that reconnects right at the end of a track no longer gets an empty stream. It plays the last seconds of the track, and the queue moves on to the next one.

## [1.0.43] - 2026-10-17

### Fixed

- With Repeat One or Repeat All, playback no longer stops at the end of a track when the kiosk has to prepare the next track itself. The same track, or the first track of the queue, plays again as the repeat mode says. Switching repeat off while that track is prepared is respected.

## [1.0.42] - 2026-10-17

### Fixed

- Moving tracks in the queue while the next track is being prepared no longer plays the tracks out of the new order.

## [1.0.41] - 2026-10-17

### Fixed

- The next track no longer fails to play when the item was removed from the queue while it was being prepared. The track after it plays instead.
- A pause no longer gets lost when it arrives while the track is prepared after falling back from Sendspin, or while the stream is rebuilt for a page that reconnected.

## [1.0.40] - 2026-10-17

### Fixed

- Pausing while the next track is being prepared no longer lets that track start playing. The track starts paused instead.
- A kiosk that was replaced or removed while its next track was being prepared no longer starts or stops playback on the browser that replaced it.
- Pausing while playback moves from Sendspin to the browser's own audio now pauses it. Before, the pause was carried out as a stop once the move finished.

## [1.0.39] - 2026-10-16

### Fixed

- The playback position of an HTML5 kiosk no longer keeps running when the page stops reporting it, for example after a reload or a switch to Sendspin: it holds after 10 seconds until the page reports again, and never runs past the end of the track.
- A fallback from Sendspin to HTML5 no longer resumes past the end of the track, which left the kiosk silent and idle: when the position is at the end, the kiosk plays the last seconds of the track and then continues with the queue.
- When a kiosk continues the queue without a handed-over item, the next podcast episode or audiobook now starts at its saved position and keeps the playback speed of the previous episode, as with Music Assistant's own handover, instead of starting at 0:00 and normal speed.

## [1.0.38] - 2026-10-16

### Fixed

- An HTML5 kiosk no longer stops with tracks still queued when the next track is removed from the queue just before the current one ends, or when a track ends before Music Assistant has handed over the next one: the kiosk continues with the track that now follows.

## [1.0.37] - 2026-10-16

### Changed

- Messages still waiting to be sent to a kiosk page are dropped when that page disconnects, instead of being sent after it is gone.

### Fixed

- Closing a kiosk page while it is being brought up to date no longer interrupts the playback work it started: a paused kiosk stays paused, a move from Sendspin to HTML5 still resumes the queue, and the other open pages still receive the rebuilt stream.

## [1.0.36] - 2026-10-16

### Fixed

- Switching Repeat One off after the repeat was handed to a kiosk no longer plays the track again; the kiosk only starts a handed-over track while the queue still plays it next.
- A kiosk page that could not be brought up to date after connecting is now disconnected and reconnects for a new attempt, and the failure is logged; previously it stayed connected without its playback state.
- Reconnecting a Sendspin kiosk page while its Sendspin player is still starting no longer creates a second player for the same identity.

## [1.0.35] - 2026-10-16

### Changed

- A connecting kiosk page is brought up to date while its own messages are already handled, so waiting for a playback command can no longer hold up the page's reports.

### Fixed

- Deleting the last upcoming track after it was handed to a kiosk no longer plays it; the kiosk ends playback after the current track.
- A kiosk page reloaded during an announcement receives the announcement right away instead of waiting until Music Assistant's announcement timeout.

## [1.0.34] - 2026-10-16

### Changed

- Messages to the pages of a kiosk are delivered in the order Music Assistant issued them, so the playback state sent to a reconnecting page can no longer be overtaken by a later track change.

### Fixed

- A page that reconnected while the track changed no longer receives the previous track after the new one; previously its position reports were ignored and the queue could stop advancing.
- Unloading the provider now also stops a Sendspin-to-HTML5 fallback that started after a connection timeout; previously it could keep preparing playback after the provider was unloaded.

## [1.0.33] - 2026-10-16

### Fixed

- When a kiosk's Sendspin client does not connect in time, playback now moves to HTML5 again; since 1.0.32 the fallback stopped before resuming playback.
- A kiosk whose stream ends well before the end of the song now reports idle and keeps the queue on that song; previously it stayed in the playing state until the next command.

## [1.0.32] - 2026-10-16

### Fixed

- After a kiosk falls back from Sendspin to HTML5, its Sendspin output becomes available again, and the next playback after reloading the kiosk in Sendspin mode uses it; previously the kiosk stayed on HTML5 until Music Assistant restarted.

## [1.0.31] - 2026-10-16

### Added

- Web Kiosk players can be muted and unmuted from Music Assistant, Home Assistant or other clients without changing their volume; muting works on HTML5 and Sendspin kiosks, survives page reloads, and is available even on browsers whose volume cannot be changed.

## [1.0.30] - 2026-10-15

### Changed

- HTML5 kiosks now receive the next queue item from Music Assistant in advance and switch to it when a track ends, so queue order, the end of the queue and resuming after an announcement follow Music Assistant's own rules.
- A kiosk that follows another Sendspin speaker now leaves that group when it falls back to HTML5, the same way as ungrouping it in Music Assistant: the other speakers keep playing or stay paused, and the kiosk stays idle with its own queue until playback is started on it.

### Fixed

- Announcements on an HTML5 kiosk end as soon as the announcement finishes instead of after Music Assistant's ten-second safety timeout, and a stream failure during an announcement no longer waits for it.

### Security

- Two browsers connecting at the same time with the same device ID and different Sendspin keys can no longer replace the identity the first one proved.

## [1.0.29] - 2026-10-15

### Fixed

- A paused kiosk following another Sendspin speaker keeps its paused song and position when it falls back to HTML5, so the next Play continues that song instead of an older queue.

## [1.0.28] - 2026-10-15

### Fixed

- Delayed position reports from a previous stream or another tab no longer move the playback clock of the current track.
- Re-enabling a kiosk that has both a Sendspin tab and an HTML5 tab connected keeps the Sendspin owner's identity instead of registering through the HTML5 tab.

## [1.0.27] - 2026-10-15

### Fixed

- A kiosk reconnecting while the next track is loading no longer seeks or pauses that new track using the previous track's position and pause state.
- A late track-end or playback-failure report from the previous stream can no longer skip or stop a replacement track that started meanwhile.
- When a kiosk following another Sendspin speaker falls back to HTML5, the current track is restored as the user who started that playback, so tracks from private music sources keep playing and stay attributed to that user.

## [1.0.26] - 2026-10-15

### Fixed

- Reloading a Sendspin kiosk as HTML5 while it plays moves playback to native output so the reloaded tab plays audio; paused playback stays paused.
- A stop or pause issued while playback moves from Sendspin to HTML5 is no longer undone by the handover.
- Reloading or removing the provider also cancels a browser-requested Sendspin-to-HTML5 handover in progress.
- Lyrics are looked up only while at least one connected kiosk shows them, avoiding metadata refreshes and external lookups for the default screen.

### Security

- A browser that only knows a device ID can no longer move a kiosk off its Sendspin output while the browser that proved that Sendspin identity is connected.

## [1.0.25] - 2026-10-15

### Fixed

- Reloading a Sendspin kiosk as HTML5 (`sendspin=0`) on the same device switches it back to native playback immediately; the device uses native output while any of its connected tabs runs in HTML5 mode.
- Falling back from Sendspin to HTML5 while the kiosk follows another Sendspin speaker continues the current track at its position on the kiosk alone, without restarting playback on the remaining speakers.
- Reloading or removing the provider cancels track-completion and metadata work in flight, so it can no longer reach a replacement kiosk with the same ID.

## [1.0.24] - 2026-10-15

### Fixed

- A kiosk opened in Sendspin mode plays its first ungrouped playback over its linked Sendspin output instead of HTML5; explicit HTML5 kiosks and the HTML5 fallback keep native playback.
- An HTML5 stream the browser cannot load or continue is reported to Music Assistant and stops playback instead of staying in a playing state; autoplay prompts and replaced streams are not treated as failures.
- Radio, audiobook and podcast playback no longer requests track lyrics.

## [1.0.23] - 2026-10-15

### Fixed

- Disabling a connected kiosk removes it from Music Assistant so it no longer accepts playback; the browser stays connected and the kiosk returns with its identity and volume capability when enabled again.
- A kiosk saved as disabled is no longer registered when its browser connects, and enabling it registers the already connected browser without a reload.
- The end of an announcement no longer skips to the next queue item; the kiosk reports idle so Music Assistant can restore the interrupted playback.
- Playback that does not belong to the active queue's current item no longer advances that queue when it ends.
- Lyrics and the energy curve follow the queue item actually dispatched to the kiosk instead of the previous track.

## [1.0.22] - 2026-10-15

### Fixed

- The Kiosk URL Builder rejects a failed MA sign-in with an unauthorized response instead of a server error on Music Assistant versions that report sign-in failures as a typed result.
- A reloaded idle HTML5 kiosk restores its MA volume, so the next playback no longer starts at full volume.
- Repeated pause commands no longer advance the reported playback position while paused.
- HTML5 play messages carry the playback speed, so variable-speed progress, lyrics and seeking stay correct without a reconnect.
- Falling back from Sendspin to native HTML5 resumes only playback that was running; a paused or stopped queue keeps its state.
- The browser sends its final position with the track-end report, so a fast stream ending between position reports still advances the queue.

## [1.0.21] - 2026-10-14

### Fixed

- Idle kiosk titles prefer the custom player name configured in MA and update after renaming; the optional Player ID badge retains the technical identifier.
- Variable-speed HTML5 playback converts stream seconds to media seconds for completion, reconnect seek, duration bounds, clock and lyrics.
- Sendspin connection and no-audio fallback resume the actual parent or group queue through native HTML5 instead of transferring from a protocol player without a queue.
- Fallback requests a replacement native stream over the kiosk socket and retains the request across connection recovery.

### Security

- Browser Sendspin bridge claims require a fresh proof of the identity's private key before registration or adoption; knowing a public client ID is insufficient.
- Browser fallback requires an ownership-verified socket, and an established kiosk cannot be rebound to a different Sendspin identity by an unrelated browser.

## [1.0.20] - 2026-10-14

### Added

- Optional current MA group-name badge, enabled with `show_group=1` or the URL builder, with live membership and name updates.

### Fixed

- Sendspin playback receives lyrics and waveform data from its active MA queue, including track changes and reconnects without an API token.
- HTML5 reconnects rebuild queued streams at the current song position through MA's server-side seek, retaining pause and updating connected tabs.
- Failed or cancelled provider startup releases HTTP and Sendspin bridge resources.

### Security

- Removed wildcard CORS so unrelated websites cannot read the kiosk dashboard, Party QR or other same-origin responses.

## [1.0.19] - 2026-10-14

### Added

- Optional enter/exit fullscreen button, enabled with `fullscreen=1` or the kiosk URL builder, with support for standard and vendor browser APIs.

### Fixed

- The status dashboard reports the active Sendspin output's playing, paused or idle state instead of the native HTML5 output's idle state.

## [1.0.18] - 2026-10-14

### Fixed

- Incoming Sendspin group playback selects the browser's linked output so MA shows its playback state instead of idle.
- Kiosk displays Sendspin track metadata and artwork without requiring a separate HTML5 playback notification; pause retains the track and stop clears it.
- Sendspin format updates no longer restart the initial-audio fallback timer and disconnect a browser that has already received audio.

## [1.0.17] - 2026-10-14

### Fixed

- Sendspin import failures are reported during provider setup instead of silently disabling the bridge.

### Security

- Kiosk and sign-in pages deny iframe embedding to prevent clickjacking of credentials and playback controls.
- Browser position and seek reports reject booleans, non-finite or negative numbers, and integers too large to represent elapsed time.

## [1.0.16] - 2026-10-14

### Fixed

- An already connected Sendspin browser is attached to its Web Kiosk player instead of leaving a second standalone player in MA.
- Player information identifies the browser and its version instead of showing Web Kiosk in both device fields.
- Explicit player removal deletes its saved configuration; temporary browser disconnection continues to preserve settings.

## [1.0.15] - 2026-10-14

### Removed

- The unused Music Assistant web URL option from the kiosk URL builder; playback continues to use the same-origin MA proxy.

### Fixed

- WebSocket connections reject foreign Origin headers before player registration, including browsers without Fetch Metadata headers.
- MA volume controls follow browser capabilities: hardware-only HTML5 volume is hidden and unsupported commands do not report an unapplied level; active Sendspin playback retains software volume control.

## [1.0.14] - 2026-10-14

### Removed

- The ineffective player idle timeout setting; normal browser disconnection retains the five-second grace period.

## [1.0.13] - 2026-10-14

### Added

- Optional TV remote navigation, lightweight visuals and supported browser screen wake lock in the URL builder.

### Changed

- Wide screens display lyrics beside the artwork with the active line centred; narrow screens retain the three-line view below the artwork.
- The bottom-left mini-player artwork shows Party QR, or the Sendspin/HTML5 emblem when Party is disabled, unavailable, or its QR cannot load.
- HTML5 starts independently of the optional Sendspin SDK; legacy browser scripts and layout have compatibility fallbacks.
- Sendspin advertises verified Opus/FLAC capabilities with PCM as the baseline and shared identity storage when persistent storage is denied.

### Fixed

- A shared browser Sendspin identity has one kiosk owner; changing device IDs transfers ownership without letting the old kiosk delete the new bridge.
- Closing a page or expiring an idle kiosk preserves its Sendspin settings; explicit player deletion still removes them.
- Connections and suspended audio are rechecked when the page or network resumes; stale WebSocket callbacks cannot replace a new connection.
- Sendspin volume controls affect the active SDK player; HTML5 devices with hardware-only volume show the device-control limitation.
- Unsupported Sendspin browsers and insecure endpoints on HTTPS pages select HTML5; initial streams with no decoded audio also fall back.

## [1.0.12] - 2026-10-14

### Changed

- Party QR data is obtained through Music Assistant's registered API commands instead of calling another provider directly.
- Provider and Sendspin setting descriptions no longer advertise an outdated MA release.

### Fixed

- Sendspin bridge registration accepts only canonical 43-character browser public-key identities.
- Bridge shutdown waits for cancelled fallback transfers, including watchdogs replaced by a new stream, before removing the client.
- Player teardown reports unexpected errors instead of silently swallowing them.
- Removed unused per-client URL-prefix storage that accumulated after browser disconnections.

## [1.0.11] - 2026-10-14

### Changed

- Stop notifications are informational and cannot cancel a stop already completed in Music Assistant.

### Fixed

- Browser completion messages identify their playback instance, so late or repeated messages cannot skip replacement tracks, including short tracks and playback after a seek.

## [1.0.10] - 2026-10-14

### Fixed

- Browser requests from other origins on the same site are rejected before opening a player WebSocket.
- HTML5 always receives a per-track MA stream, even when crossfade, audio overlays, or plugins require queue flow mode.

## [1.0.9] - 2026-10-14

### Changed

- The URL builder places MA access tokens in the URL fragment; the kiosk stores and clears them from the visible address. Legacy query tokens remain supported.
- The queue display follows a window around the current track, including queues longer than 200 items.
- Expected Music Assistant failures remain recoverable while programming errors are reported.

### Fixed

- Simultaneous browser connections reuse a single player registration.
- Open kiosk pages remain registered during idle periods, and provider reloads remove disabled players and await pending removals.
- Queue artwork and text are rendered without inserting media metadata into HTML.
- Sendspin progress, visualizer, and lyrics follow the SDK playback clock without requiring a token or visible queue.

## [1.0.8] - 2026-10-14

### Added

- Click the Party QR to show it in the large artwork area; click again or press Escape to close it.
- Idle players show their Player ID and the running Music Assistant version.
- Provider settings can require Music Assistant sign-in for the kiosk URL builder.

### Changed

- Official HTML5 and Sendspin artwork replaces the ASCII project marks.
- The canonical `/kiosk` URL opens Sendspin with additions disabled; the URL builder enables each addition, including Player ID, explicitly.
- Project artwork also supplies the background when there is no track.

## [1.0.7] - 2026-10-13

### Changed

- The Party join QR code appears on the right side of the player controls, which stay visible while a party is active.

## [1.0.6] - 2026-10-13

### Added

- The registered player ID is visible in the kiosk interface.

### Changed

- Kiosk playback controls follow the Music Assistant player bar design, with track details, matching icons, responsive layout and a volume panel.
- Narrow screens use a floating mobile player card with Play/Pause, inline volume and a seek bar; short screens place artwork beside track details.

## [1.0.5] - 2026-10-13

### Fixed

- Browsers opened over plain HTTP can register a new kiosk player without a previously saved device ID.

## [1.0.4] - 2026-10-13

### Changed

- Third-party license notices are included in the Sendspin browser bundle instead of separate files.

## [1.0.3] - 2026-10-13

### Changed

- The Sendspin client now ships as one compact browser bundle built from locked dependencies, with the original licenses included.

## [1.0.2] - 2026-10-13

### Fixed

- Compatibility with import-path rewriting during upstream synchronization.

## [1.0.1] - 2026-10-13

### Fixed

- Compatibility with the current Music Assistant development branch.

## [1.0.0] - 2026-10-09

### Added

- The kiosk shows a Sendspin pairing code when the server asks the browser to pair.

### Changed

- The page is the kiosk player. `/web` and `/web?kiosk=1` both open it. Choose music in Music Assistant. Library browsing and search are no longer part of this page.
- The kiosk has a volume slider. It shows the full length of the current item and restores the playback position when the page reconnects, including while paused.
- When the current item has no cover, the art slot shows an ASCII emblem: Music Assistant during normal playback, and Sendspin when `sendspin=1`. A cover replaces the emblem.
- Closing the kiosk page removes its player from Music Assistant. Reloading the page keeps the player. An idle player still leaves after `player_idle_timeout`.
- Sendspin sync now targets Music Assistant 2.11. The kiosk vendors sendspin-js 5.0.0 and registers its bridge under the browser's own Sendspin identity, so a synchronized group can hand playback to that browser. The previous `spb_wk_` client id is no longer used.
- Browsers without WebCodecs stay on FLAC/PCM. Opus through the unpackaged `opus-encdec` fallback is not shipped with the kiosk.
- The visualizer draws the track's stored energy curve as 48 bars around the playhead. A track without analysis, or `viz=0`, leaves the canvas empty.
- Lyrics are three centered lines under the artist. Timed lines follow the playback clock. Lines without timestamps move across the song. `lyrics=0` hides them.
- Playback controls sit below the seek bar.

### Fixed

- Sendspin mode loads in the browser. The crypto libraries sendspin-js imports (`@noble/curves`, `@noble/hashes`, and `@noble/ciphers`) are vendored beside the client, with paths a browser can open.
- A kiosk opened with `sendspin=1` plays the Web Kiosk stream. It was ignoring that stream, so playback started in Music Assistant produced silence unless a separate Sendspin stream was already running.
- The first tap or key press on the page allows audio. Later tracks start on their own while that page stays open. The prompt stays up until playback actually starts.
- The page shows the cover, title, energy bars, lyrics, and party code without a Music Assistant token.
- When a track ends, the next queue item starts. The last item stops playback instead of leaving the player in the playing state.
- The party code is shown while guest access is on.

## [0.1.1] - 2026-08-28

### Fixed

- Localized the kiosk URL configuration description through the provider strings catalog.
- Hardened local development setup when the expected Music Assistant checkout path is occupied.

## [0.1.0] - 2026-08-25

### Added

- Standalone Web Kiosk player provider: turn any browser into a fullscreen Music Assistant kiosk player.
- HTML5 playback through the Music Assistant streamserver with WebSocket push control.
- Library browsing, search, and playback control through Music Assistant's native JSON-RPC and WebSocket APIs.
- Fullscreen kiosk overlays: visualizer, synced lyrics, party QR code, and queue display.
- Kiosk URL builder on the status dashboard and a copyable kiosk URL config entry.
- Sendspin multiroom sync via a web-kiosk bridge role with automatic HTTP fallback.
