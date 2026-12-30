self.Module = {
  locateFile: function(path) {
    return "https://cdn.jsdelivr.net/npm/stockfish@19.0.2/" + path;
  }
};

importScripts(
  "https://cdn.jsdelivr.net/npm/stockfish@19.0.2/stockfish-19-lite-single.js"
);

