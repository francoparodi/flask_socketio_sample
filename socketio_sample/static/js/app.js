// Client side of the sample: send messages, control the ticker, log what the server pushes.
(function () {
  "use strict";

  const socket = io();
  const log = document.getElementById("log");
  const status = document.getElementById("status");
  const input = document.getElementById("message-text");

  function append(line) {
    // Newest entries first; textContent avoids injecting HTML sent by other clients.
    log.textContent = `${line}\n${log.textContent}`;
  }

  function time(isoTimestamp) {
    return new Date(isoTimestamp).toLocaleTimeString();
  }

  socket.on("connect", () => {
    status.textContent = `connected as ${socket.id}`;
  });

  socket.on("disconnect", () => {
    status.textContent = "disconnected";
  });

  socket.on("chat_message", (msg) => {
    append(`[${time(msg.timestamp)}] ${msg.sender}: ${msg.text}`);
  });

  socket.on("tick", (tick) => {
    append(`[${time(tick.timestamp)}] tick #${tick.count} (started by ${tick.startedBy})`);
  });

  socket.on("ticker_status", (s) => {
    const state = s.running ? "running" : "stopped";
    append(s.changed ? `ticker ${state}` : `ticker already ${state}`);
  });

  document.getElementById("message-form").addEventListener("submit", (event) => {
    event.preventDefault();
    if (input.value) {
      socket.emit("send_message", { text: input.value });
      input.value = "";
    }
  });

  document.getElementById("start-ticker").addEventListener("click", () => socket.emit("start_ticker"));
  document.getElementById("stop-ticker").addEventListener("click", () => socket.emit("stop_ticker"));
  document.getElementById("clear-log").addEventListener("click", () => {
    log.textContent = "";
  });
})();
