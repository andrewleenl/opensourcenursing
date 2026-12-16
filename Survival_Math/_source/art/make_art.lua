-- Survival Math pixel art. Run in Aseprite batch mode from the _source folder:
--   Aseprite.exe -b --script-param out=<folder for the files> --script art\make_art.lua
-- It writes, for every drawing, an editable .aseprite file and a .png enlarged for the book.
-- Nothing here is traced or copied: every drawing is built from the shapes below.

local OUT = app.params["out"] or "."
local pc = app.pixelColor

local HEX = {
  k = "12233B", -- outline
  n = "1E3A5F", -- navy (the book's main colour)
  b = "2B547E", -- mid blue
  s = "8DB7E3", -- sky / liquid
  i = "DCEBFA", -- ice
  w = "FFFFFF",
  c = "FBF6E6", -- cream
  g = "C9D3DF", -- light grey
  d = "6B7887", -- grey
  r = "B3261E", -- maple red (the book's accent)
  p = "F2B8B2", -- pink
  o = "E0A030", -- amber
  y = "FFD86B", -- yellow
  G = "2E6B47", -- green
  l = "9BE0AF", -- light green
  t = "8C5A32", -- brown
  e = "D9A577", -- tan
  v = "5A4B81", -- violet
}
local COL = {}
for key, h in pairs(HEX) do
  COL[key] = pc.rgba(tonumber(h:sub(1, 2), 16), tonumber(h:sub(3, 4), 16), tonumber(h:sub(5, 6), 16), 255)
end
local CLEAR = pc.rgba(0, 0, 0, 0)

-- ------------------------------------------------------------------ drawing helpers
local img, W, Hh
local function begin(w, h) W, Hh = w, h; img = Image(w, h, ColorMode.RGB); img:clear(CLEAR) end
local function P(x, y, c)
  x, y = math.floor(x + 0.5), math.floor(y + 0.5)
  if x >= 0 and y >= 0 and x < W and y < Hh then img:drawPixel(x, y, c == "." and CLEAR or COL[c]) end
end
local function R(x, y, w, h, c) for yy = y, y + h - 1 do for xx = x, x + w - 1 do P(xx, yy, c) end end end
local function H(x, y, n, c) R(x, y, n, 1, c) end
local function V(x, y, n, c) R(x, y, 1, n, c) end
local function C(cx, cy, r, c)
  for dy = -r, r do for dx = -r, r do
    if dx * dx + dy * dy <= r * r + r * 0.8 then P(cx + dx, cy + dy, c) end
  end end
end
local function L(x1, y1, x2, y2, c)
  local n = math.max(math.abs(x2 - x1), math.abs(y2 - y1))
  if n == 0 then P(x1, y1, c) return end
  for s = 0, n do P(x1 + (x2 - x1) * s / n, y1 + (y2 - y1) * s / n, c) end
end
-- rows of text: each letter is a colour key, "." is empty
local function G_(x, y, rows)
  for j, row in ipairs(rows) do
    for i2 = 1, #row do
      local ch = row:sub(i2, i2)
      if ch ~= "." and ch ~= " " then P(x + i2 - 1, y + j - 1, ch) end
    end
  end
end
local function opaque(x, y)
  if x < 0 or y < 0 or x >= W or y >= Hh then return false end
  return pc.rgbaA(img:getPixel(x, y)) > 0
end
-- a dark line around everything drawn so far
local function outline()
  local hits = {}
  for y = 0, Hh - 1 do for x = 0, W - 1 do
    if not opaque(x, y) and (opaque(x - 1, y) or opaque(x + 1, y) or opaque(x, y - 1) or opaque(x, y + 1)) then
      hits[#hits + 1] = { x, y }
    end
  end end
  for _, h in ipairs(hits) do P(h[1], h[2], "k") end
end
local function drop(x, y, c) -- a 5 x 7 drop with its tip at x, y
  P(x, y, c); R(x - 1, y + 1, 3, 2, c); R(x - 2, y + 3, 5, 3, c); R(x - 1, y + 6, 3, 1, c); P(x - 1, y + 4, "w")
end

local function save(name, scale)
  local spr = Sprite(W, Hh, ColorMode.RGB)
  spr.cels[1].image = img
  spr:saveAs(app.fs.joinPath(OUT, name .. ".aseprite"))
  spr:close()
  local big = Image(W * scale, Hh * scale, ColorMode.RGB)
  big:clear(CLEAR)
  for y = 0, Hh - 1 do for x = 0, W - 1 do
    local px = img:getPixel(x, y)
    if pc.rgbaA(px) > 0 then
      for yy = 0, scale - 1 do for xx = 0, scale - 1 do big:drawPixel(x * scale + xx, y * scale + yy, px) end end
    end
  end end
  local out = Sprite(W * scale, Hh * scale, ColorMode.RGB)
  out.cels[1].image = big
  out:saveCopyAs(app.fs.joinPath(OUT, name .. ".png"))
  out:close()
end

-- ------------------------------------------------------------------ Cal, the calculator
-- drawn at an offset so the hero scene can reuse it
local function cal(ox, oy, wave)
  R(ox + 8, oy + 3, 16, 23, "n")
  P(ox + 8, oy + 3, "."); P(ox + 23, oy + 3, "."); P(ox + 8, oy + 25, "."); P(ox + 23, oy + 25, ".")
  H(ox + 9, oy + 4, 14, "b")
  R(ox + 10, oy + 6, 12, 7, "l")                      -- the screen is the face
  R(ox + 13, oy + 8, 2, 2, "k"); R(ox + 18, oy + 8, 2, 2, "k")
  P(ox + 13, oy + 8, "w"); P(ox + 18, oy + 8, "w")
  P(ox + 14, oy + 11, "k"); H(ox + 15, oy + 11, 2, "k"); P(ox + 17, oy + 11, "k"); P(ox + 13, oy + 10, "G"); P(ox + 18, oy + 10, "G")
  for row = 0, 2 do for col = 0, 2 do                 -- the keys
    local key = "c"
    if col == 2 then key = "r" end
    if col == 2 and row == 2 then key = "o" end
    R(ox + 10 + col * 4, oy + 15 + row * 3, 3, 2, key)
  end end
  R(ox + 11, oy + 26, 3, 3, "n"); R(ox + 18, oy + 26, 3, 3, "n")   -- legs
  R(ox + 10, oy + 29, 4, 1, "r"); R(ox + 18, oy + 29, 4, 1, "r")   -- boots
  if wave then
    L(ox + 7, oy + 15, ox + 4, oy + 10, "n"); L(ox + 6, oy + 15, ox + 3, oy + 10, "n"); R(ox + 2, oy + 8, 3, 3, "c")
  else
    R(ox + 5, oy + 14, 3, 2, "n"); R(ox + 4, oy + 16, 2, 3, "n"); R(ox + 3, oy + 19, 3, 2, "c")
  end
  R(ox + 24, oy + 14, 3, 2, "n"); R(ox + 26, oy + 16, 2, 3, "n"); R(ox + 26, oy + 19, 3, 2, "c")
end

-- ------------------------------------------------------------------ the chapter badges, 32 x 32
local ICON = {}

ICON[1] = function() -- Start here: Cal waves hello
  cal(0, 1, true)
end

ICON[2] = function() -- Units: a balance. One big weight equals many small ones.
  R(10, 27, 12, 2, "d"); R(13, 25, 6, 2, "d"); R(15, 7, 2, 18, "g"); C(16, 5, 2, "r")
  R(4, 8, 24, 2, "n")
  L(5, 10, 2, 19, "d"); L(6, 10, 9, 19, "d"); R(1, 20, 10, 2, "o")
  L(26, 10, 23, 19, "d"); L(25, 10, 29, 19, "d"); R(21, 20, 10, 2, "o")
  R(3, 14, 6, 6, "r"); H(4, 15, 4, "p"); R(5, 12, 2, 2, "r")
  R(23, 16, 2, 4, "s"); R(26, 16, 2, 4, "s"); R(24, 12, 3, 4, "s"); P(24, 12, "i"); P(23, 16, "i"); P(26, 16, "i")
end

ICON[3] = function() -- Reading the order and the label: a bottle under a magnifying glass
  R(9, 2, 10, 4, "c"); H(9, 5, 10, "g"); R(11, 6, 6, 2, "g")
  R(6, 8, 16, 21, "o"); P(6, 8, "."); P(21, 8, "."); P(6, 28, "."); P(21, 28, "."); V(7, 10, 17, "y")
  R(6, 13, 16, 11, "c")
  H(8, 15, 9, "n"); H(8, 16, 9, "n"); H(8, 18, 12, "d"); H(8, 20, 7, "r"); H(8, 22, 10, "d")
  C(23, 21, 6, "n"); C(23, 21, 4, "i"); P(21, 19, "w"); P(22, 18, "w"); H(21, 22, 5, "r")
  L(27, 26, 30, 29, "t"); L(28, 26, 31, 29, "t"); L(27, 27, 30, 30, "t")
end

ICON[4] = function() -- Tablets and capsules
  C(12, 11, 8, "c"); H(5, 11, 15, "g"); H(5, 12, 15, "d")
  L(8, 6, 11, 5, "w"); H(8, 16, 6, "g")
  R(12, 20, 17, 8, "r"); R(20, 20, 9, 8, "c")
  P(12, 20, "."); P(12, 27, "."); P(28, 20, "."); P(28, 27, "."); P(13, 20, "."); P(13, 27, "."); P(27, 20, "."); P(27, 27, ".")
  P(12, 21, "."); P(12, 26, "."); P(28, 21, "."); P(28, 26, ".")
  H(15, 22, 4, "p"); H(22, 22, 4, "w"); V(20, 20, 8, "g")
end

ICON[5] = function() -- Oral liquids: a medicine cup
  for y = 8, 27 do
    local inset = math.floor((y - 8) / 5)
    H(5 + inset, y, 22 - inset * 2, y >= 17 and "r" or "i")
  end
  H(4, 7, 24, "g"); H(4, 6, 24, "w")
  for y = 17, 18 do local inset = math.floor((y - 8) / 5); H(5 + inset, y, 22 - inset * 2, "p") end
  H(18, 10, 6, "d"); H(20, 13, 4, "d"); H(18, 16, 6, "d"); H(20, 20, 3, "c"); H(18, 23, 5, "c")
  V(7, 9, 6, "w"); V(8, 20, 5, "p")
  drop(27, 0, "r")
end

ICON[6] = function() -- Injections: a syringe
  R(0, 10, 2, 12, "d"); R(2, 15, 7, 2, "g")
  R(9, 8, 2, 16, "n")
  R(11, 10, 14, 12, "w"); R(15, 11, 10, 10, "s"); R(13, 11, 2, 10, "k"); H(11, 10, 14, "g"); H(11, 21, 14, "g")
  V(17, 10, 4, "n"); V(20, 10, 3, "n"); V(23, 10, 4, "n"); H(16, 18, 7, "i")
  R(25, 13, 2, 6, "n"); R(27, 15, 1, 2, "d"); H(28, 15, 3, "g"); H(28, 16, 3, "d")
  drop(29, 21, "s")
end

ICON[7] = function() -- Reconstitution: powder in a vial, and the liquid that goes in
  R(11, 2, 10, 3, "r"); H(12, 2, 8, "p"); R(12, 5, 8, 2, "g")
  R(9, 7, 14, 2, "i"); R(8, 9, 16, 20, "i"); P(8, 28, "."); P(23, 28, ".")
  R(9, 21, 14, 7, "c"); G_(9, 20, { "..c...cc...c.c", "cccccccccccccc" })
  P(11, 23, "g"); P(15, 25, "g"); P(19, 22, "g"); P(13, 26, "g"); P(20, 26, "g"); P(17, 23, "g")
  R(8, 11, 16, 6, "s"); H(10, 13, 9, "n"); H(10, 15, 6, "w")
  V(10, 9, 2, "w")
  drop(28, 3, "s"); P(28, 12, "s"); P(28, 14, "s")
  L(27, 17, 24, 19, "s")
end

ICON[8] = function() -- Weight-based doses: a weight on a scale
  R(13, 2, 6, 2, "k"); R(12, 3, 2, 5, "k"); R(18, 3, 2, 5, "k")
  for y = 8, 17 do local grow = math.floor((y - 8) / 3); H(9 - grow, y, 14 + grow * 2, "n") end
  H(10, 9, 3, "b"); V(9, 11, 5, "b")
  G_(11, 11, { "w.w.www", "ww..w.w", "w.w.www", "......w", "....www" })
  R(3, 19, 26, 2, "d"); R(2, 21, 28, 8, "g"); R(4, 29, 4, 1, "d"); R(24, 29, 4, 1, "d")
  R(10, 22, 12, 6, "c"); V(12, 22, 2, "d"); V(15, 22, 2, "d"); V(18, 22, 2, "d"); V(20, 22, 2, "d"); L(16, 27, 18, 23, "r")
end

ICON[9] = function() -- Pediatric safe-dose ranges: a teddy bear
  C(8, 8, 5, "t"); C(24, 8, 5, "t"); C(8, 8, 2, "e"); C(24, 8, 2, "e")
  C(16, 17, 11, "t")
  C(16, 21, 5, "e"); R(14, 18, 5, 3, "k"); P(14, 18, "e"); P(18, 18, "e"); P(15, 18, "d")
  V(16, 21, 2, "k"); P(15, 23, "k"); P(17, 23, "k"); P(14, 22, "k"); P(18, 22, "k")
  R(10, 13, 3, 3, "k"); R(20, 13, 3, 3, "k"); P(10, 13, "w"); P(20, 13, "w")
  R(7, 18, 2, 2, "p"); R(23, 18, 2, 2, "p")
  R(21, 3, 8, 4, "c"); R(24, 4, 2, 2, "r"); P(22, 4, "g"); P(27, 5, "g")   -- a small bandage
end

ICON[10] = function() -- IV pump
  R(2, 0, 2, 32, "d"); R(4, 12, 3, 4, "d")
  R(7, 4, 20, 23, "g"); H(7, 4, 20, "w"); V(26, 5, 22, "d")
  R(9, 7, 16, 8, "n")
  G_(11, 9, { "lll.lll....l.l", "l.l...l....l.l", "lll.lll....lll", "l.l...l......l", "lll.lll.l....l" })
  R(9, 17, 4, 3, "c"); R(14, 17, 4, 3, "c"); R(20, 17, 5, 3, "r")
  R(9, 22, 4, 3, "c"); R(14, 22, 4, 3, "c"); R(20, 22, 5, 3, "G")
  V(16, 27, 2, "s"); L(16, 29, 22, 31, "s"); V(17, 0, 4, "s")
end

ICON[11] = function() -- Gravity drip: the drip chamber and the roller clamp
  R(15, 0, 2, 4, "d"); R(10, 4, 12, 2, "n")
  R(11, 6, 10, 14, "i"); R(12, 14, 8, 6, "s"); H(12, 13, 8, "w")
  drop(16, 6, "s"); V(12, 7, 5, "w")
  R(10, 20, 12, 2, "n"); R(15, 22, 2, 10, "s")
  R(11, 24, 10, 6, "r"); C(17, 27, 2, "c"); P(17, 27, "d"); H(12, 24, 8, "p")
  drop(26, 12, "s"); drop(5, 18, "s")
end

ICON[12] = function() -- Insulin: a pen, and the drop of blood for the glucose check
  R(0, 14, 3, 8, "o"); V(1, 15, 6, "y")
  R(3, 13, 17, 10, "n"); H(3, 13, 17, "b")
  R(6, 15, 6, 6, "c"); G_(7, 16, { "n.nn", "n..n", "n.nn", "n.n.", "n.nn" })
  R(20, 14, 7, 8, "i"); R(21, 15, 5, 6, "s"); V(23, 14, 3, "n"); V(25, 14, 2, "n")
  R(27, 16, 2, 4, "d"); H(29, 17, 3, "g"); H(29, 18, 3, "d")
  drop(15, 1, "r"); R(22, 3, 7, 5, "c"); H(23, 5, 5, "r"); V(25, 4, 3, "r")   -- blood drop and a test strip
end

ICON[13] = function() -- Heparin and other infusions: the bag, with a high-alert flag
  R(14, 0, 4, 3, "d"); R(15, 1, 2, 1, ".")
  R(8, 3, 16, 21, "i"); P(8, 3, "."); P(23, 3, "."); P(8, 23, "."); P(23, 23, ".")
  R(9, 13, 14, 10, "s"); H(9, 12, 14, "w"); V(10, 5, 6, "w")
  R(11, 6, 10, 6, "c"); H(12, 7, 8, "r"); H(12, 8, 8, "r"); H(12, 10, 5, "d")
  H(20, 15, 3, "n"); H(21, 18, 2, "n"); H(20, 21, 3, "n")
  R(11, 24, 3, 3, "n"); R(18, 24, 3, 3, "n"); R(19, 27, 1, 5, "s")
  G_(0, 20, { "....r....", "...rrr...", "...rcr...", "..rrcrr..", "..rrcrr..", ".rrrrrrr.", ".rrrcrrr.", "rrrrrrrrr" })
end

ICON[14] = function() -- Intake and output: a measuring jug, with what goes in and what comes out
  R(9, 9, 14, 20, "i"); P(9, 28, "."); P(22, 28, "."); H(8, 8, 16, "g"); P(7, 7, "g"); P(8, 7, "g")
  R(10, 17, 12, 11, "s"); H(10, 16, 12, "w")
  H(10, 11, 4, "d"); H(10, 14, 2, "d"); H(10, 19, 4, "n"); H(10, 22, 2, "n"); H(10, 25, 4, "n")
  R(23, 12, 4, 2, "g"); R(26, 12, 2, 11, "g"); R(23, 21, 4, 2, "g")
  G_(1, 1, { "..G..", "..G..", "..G..", "..G..", "GGGGG", ".GGG.", "..G.." })
  G_(26, 0, { "..r..", ".rrr.", "rrrrr", "..r..", "..r..", "..r..", "..r.." })
end

ICON[15] = function() -- The Survival Test: the flag on the summit
  for y = 10, 29 do
    local half = math.floor((y - 10) * 0.75) + 1
    H(15 - half, y, half * 2 + 1, "b")
    if y > 14 then H(15 - half, y, math.floor(half * 0.7), "n") end
  end
  G_(11, 10, { "....w....", "...www...", "..wwwww..", ".www.www.", "ww.....ww" })
  R(15, 1, 1, 10, "t"); R(16, 1, 8, 5, "r"); P(23, 3, "."); P(22, 3, "."); H(16, 1, 8, "p")
  P(3, 4, "y"); P(28, 9, "y"); P(5, 12, "y"); H(26, 3, 3, "y"); V(27, 2, 3, "y")
  R(0, 30, 32, 2, "G")
end

ICON["A"] = function() -- The online appendix: a dial you turn up and down
  C(16, 16, 13, "n"); C(16, 16, 11, "c")
  for a = 0, 8 do
    local t = math.pi * (0.85 + a * 0.1625)
    P(16 + math.cos(t) * 9.5, 16 + math.sin(t) * 9.5, a > 5 and "r" or "n")
    P(16 + math.cos(t) * 8.5, 16 + math.sin(t) * 8.5, a > 5 and "r" or "n")
  end
  L(16, 16, 22, 10, "r"); L(16, 17, 22, 11, "r"); C(16, 16, 2, "k")
  R(11, 21, 10, 4, "n"); H(13, 22, 6, "l"); H(13, 23, 3, "l")
end

local names = {}
for _, n in ipairs({ 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, "A" }) do
  begin(32, 32)
  ICON[n]()
  outline()
  local name = type(n) == "number" and string.format("badge%02d", n) or "badgeA"
  save(name, 8)
  names[#names + 1] = name
end

-- ------------------------------------------------------------------ the hero scene: base camp at night, 192 x 64
begin(192, 64)
R(0, 0, 192, 20, "k"); R(0, 20, 192, 32, "n")
for x = 0, 191 do                                          -- dithered bands between the sky colours
  if (x % 2) == 0 then P(x, 19, "n") end
  if (x % 4) == 1 then P(x, 18, "n") end
end
local seed = 7
local function rnd(n) seed = (seed * 1103515245 + 12345) % 2147483648; return seed % n end
for _ = 1, 70 do
  local x, y = rnd(192), rnd(34)
  P(x, y, rnd(4) == 0 and "y" or (rnd(2) == 0 and "i" or "s"))
end
C(168, 11, 6, "c"); C(171, 9, 5, "k"); P(160, 5, "y"); P(178, 18, "w")   -- a crescent moon
-- the constellation: D ÷ H × Q
local function star(x, y) P(x, y, "w"); P(x - 1, y, "s"); P(x + 1, y, "s"); P(x, y - 1, "s"); P(x, y + 1, "s") end
local function chain(pts) for q = 1, #pts - 1 do L(pts[q][1], pts[q][2], pts[q + 1][1], pts[q + 1][2], "b") end; for _, pt in ipairs(pts) do star(pt[1], pt[2]) end end
chain({ { 62, 5 }, { 62, 17 }, { 68, 15 }, { 70, 11 }, { 68, 7 }, { 62, 5 } })                 -- D
chain({ { 78, 11 }, { 86, 11 } }); star(82, 7); star(82, 15)                                   -- ÷
chain({ { 94, 5 }, { 94, 17 } }); chain({ { 102, 5 }, { 102, 17 } }); chain({ { 94, 11 }, { 102, 11 } }) -- H
chain({ { 110, 7 }, { 118, 15 } }); chain({ { 118, 7 }, { 110, 15 } })                          -- ×
chain({ { 130, 5 }, { 126, 8 }, { 126, 14 }, { 130, 17 }, { 134, 14 }, { 134, 8 }, { 130, 5 } }); chain({ { 132, 14 }, { 137, 18 } }) -- Q
-- far and near mountains
for x = 0, 191 do
  local far = 34 + math.floor(6 * math.sin(x / 17) + 4 * math.sin(x / 7 + 1) + 0.5)
  V(x, far, 52 - far, "b")
  if far < 32 then P(x, far, "s"); if far < 30 then P(x, far + 1, "i") end end
end
for x = 0, 191 do
  local near = 44 + math.floor(4 * math.sin(x / 23 + 2) + 3 * math.sin(x / 9) + 0.5)
  V(x, near, 54 - near, "k")
end
R(0, 52, 192, 12, "G"); H(0, 52, 192, "l")
for q = 0, 40 do P(rnd(192), 54 + rnd(9), "l") end
for q = 0, 30 do P(rnd(192), 54 + rnd(9), "k") end
-- the tent
for y = 30, 55 do
  local half = (y - 30) * 0.9
  H(40 - half, y, half * 2 + 1, "c")
  H(40 - half, y, math.max(1, half * 0.35), "g")
end
for y = 42, 55 do local half = (y - 42) * 0.45; H(40 - half, y, half * 2 + 1, "k") end
G_(38, 34, { "rr.rr", "rrrrr", ".rrr.", "..r.." })   -- a heart, not a red cross: that emblem is protected in Canada
L(40, 30, 40, 25, "t"); R(41, 25, 6, 4, "r"); P(46, 27, ".")
L(16, 56, 22, 50, "t"); L(64, 56, 58, 50, "t")
-- the camp fire and its glow
for y = 50, 57 do for x = 82, 112 do
  local dx, dy = (x - 97) / 15, (y - 56) / 6
  if dx * dx + dy * dy < 1 and ((x + y) % 2 == 0) then P(x, y, "o") end
end end
L(91, 57, 103, 54, "t"); L(91, 54, 103, 57, "t"); L(91, 58, 103, 55, "t")
G_(93, 44, { "....o....", "...oo....", "...ooo.o.", "..oyoo.o.", "..oyyooo.", ".ooyyyoo.", ".oyywyyo.", "ooyywwyoo", ".oyywwyo.", "..ooyoo.." })
P(99, 40, "o"); P(95, 38, "y"); P(101, 35, "o")
-- a signpost
R(150, 38, 2, 20, "t"); R(143, 39, 16, 5, "e"); P(159, 41, "e"); P(160, 41, "e"); P(159, 40, "e"); P(159, 42, "e")
H(145, 41, 9, "t"); R(145, 46, 14, 5, "e"); P(144, 48, "e"); P(143, 48, "e"); H(148, 48, 8, "r")
-- Cal sits by the fire, lit from the left
local scene = img
begin(34, 34)
cal(1, 1, true)
V(9, 5, 21, "o")
outline()
local sticker = img
img, W, Hh = scene, 192, 64
for y = 0, 33 do for x = 0, 33 do
  local px = sticker:getPixel(x, y)
  if pc.rgbaA(px) > 0 then img:drawPixel(112 + x, 27 + y, px) end
end end
-- a first-aid pack with a heart
R(70, 49, 9, 9, "r"); R(72, 47, 5, 2, "t"); G_(71, 51, { ".cc.cc.", "ccccccc", ".ccccc.", "..ccc..", "...c..." })
save("hero", 6)

-- ------------------------------------------------------------------ small pieces for the page design
-- a row of stars and mountains, used as a strip along the top of a part page: 96 x 16
begin(96, 16)
R(0, 0, 96, 16, "n")
seed = 21
for _ = 1, 7 do P(rnd(96), rnd(6), rnd(3) == 0 and "y" or "s") end
for x = 0, 95 do
  local m = 10 + math.floor(3 * math.sin(x / 9) + 2 * math.sin(x / 4 + 1) + 0.5)
  V(x, m, 16 - m, "k")
  if m < 9 then P(x, m, "s") end
end
save("ridge", 8)

return "wrote " .. #names .. " badges, hero, ridge to " .. OUT
