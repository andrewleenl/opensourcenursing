-- Survival Math teaching figures. Run in Aseprite batch mode from the _source folder:
--   Aseprite.exe -b --script-param out=art --script art\make_figures.lua
-- Writes fig_*.aseprite (editable) and fig_*.png (4 times size, used by the build).
-- Every number drawn here comes from a worked example in the chapter the figure sits in.
-- If an example changes, change the figure to match.
-- In text, "~" draws the divide sign and "*" draws the times sign.

local OUT = app.params["out"] or "."
local pc = app.pixelColor

local HEX = {
  k = "12233B", n = "1E3A5F", b = "2B547E", s = "8DB7E3", i = "DCEBFA", w = "FFFFFF",
  c = "FBF6E6", q = "F0E8CF", g = "C9D3DF", d = "536070", r = "B3261E", p = "F2B8B2",
  o = "E0A030", y = "FFD86B", G = "2E6B47", l = "9BE0AF", t = "8C5A32", e = "D9A577",
  a = "F6C9A0", -- syrup
  m = "A9B8C9", -- metal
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
local function RR(x, y, w, h, c) -- a rectangle with the corners taken off
  R(x, y, w, h, c); P(x, y, "."); P(x + w - 1, y, "."); P(x, y + h - 1, "."); P(x + w - 1, y + h - 1, ".")
end
local function opaque(x, y)
  if x < 0 or y < 0 or x >= W or y >= Hh then return false end
  return pc.rgbaA(img:getPixel(x, y)) > 0
end
local function outline()
  local hits = {}
  for y = 0, Hh - 1 do for x = 0, W - 1 do
    if not opaque(x, y) and (opaque(x - 1, y) or opaque(x + 1, y) or opaque(x, y - 1) or opaque(x, y + 1)) then
      hits[#hits + 1] = { x, y }
    end
  end end
  for _, h in ipairs(hits) do P(h[1], h[2], "k") end
end
local function drop(x, y, c)
  P(x, y, c); R(x - 1, y + 1, 3, 2, c); R(x - 2, y + 3, 5, 3, c); R(x - 1, y + 6, 3, 1, c); P(x - 1, y + 4, "w")
end
-- graph paper behind everything, and a frame
local function paper()
  for y = 0, Hh - 1 do for x = 0, W - 1 do
    if not opaque(x, y) then P(x, y, (x % 8 == 0 or y % 8 == 0) and "q" or "c") end
  end end
  R(0, 0, W, 2, "k"); R(0, Hh - 2, W, 2, "k"); R(0, 0, 2, Hh, "k"); R(W - 2, 0, 2, Hh, "k")
end

-- ------------------------------------------------------------------ a 5 x 7 pixel font
local F = {
  A = ".###./#...#/#...#/#####/#...#/#...#/#...#", B = "####./#...#/#...#/####./#...#/#...#/####.",
  C = ".###./#...#/#..../#..../#..../#...#/.###.", D = "####./#...#/#...#/#...#/#...#/#...#/####.",
  E = "#####/#..../#..../####./#..../#..../#####", F = "#####/#..../#..../####./#..../#..../#....",
  G = ".###./#...#/#..../#.###/#...#/#...#/.###.", H = "#...#/#...#/#...#/#####/#...#/#...#/#...#",
  I = "###/.#./.#./.#./.#./.#./###", J = "..###/...#./...#./...#./...#./#..#./.##..",
  K = "#...#/#..#./#.#../##.../#.#../#..#./#...#", L = "#..../#..../#..../#..../#..../#..../#####",
  M = "#...#/##.##/#.#.#/#.#.#/#...#/#...#/#...#", N = "#...#/##..#/#.#.#/#..##/#...#/#...#/#...#",
  O = ".###./#...#/#...#/#...#/#...#/#...#/.###.", P = "####./#...#/#...#/####./#..../#..../#....",
  Q = ".###./#...#/#...#/#...#/#.#.#/#..#./.##.#", R = "####./#...#/#...#/####./#.#../#..#./#...#",
  S = ".####/#..../#..../.###./....#/....#/####.", T = "#####/..#../..#../..#../..#../..#../..#..",
  U = "#...#/#...#/#...#/#...#/#...#/#...#/.###.", V = "#...#/#...#/#...#/#...#/#...#/.#.#./..#..",
  W = "#...#/#...#/#...#/#.#.#/#.#.#/##.##/#...#", X = "#...#/#...#/.#.#./..#../.#.#./#...#/#...#",
  Y = "#...#/#...#/.#.#./..#../..#../..#../..#..", Z = "#####/....#/...#./..#../.#.../#..../#####",
  a = "...../...../.###./....#/.####/#...#/.####", b = "#..../#..../####./#...#/#...#/#...#/####.",
  c = "...../...../.###./#..../#..../#...#/.###.", d = "....#/....#/.####/#...#/#...#/#...#/.####",
  e = "...../...../.###./#...#/#####/#..../.###.", f = "..##/.#../###./.#../.#../.#../.#..",
  g = "...../...../.####/#...#/#...#/.####/....#/.###.", h = "#..../#..../####./#...#/#...#/#...#/#...#",
  i = "#/./#/#/#/#/#", j = "..#/.../..#/..#/..#/..#/..#/#.#/.#.",
  k = "#.../#.../#..#/#.#./##../#.#./#..#", l = "#/#/#/#/#/#/#",
  m = "...../...../##.#./#.#.#/#.#.#/#.#.#/#.#.#", n = "...../...../####./#...#/#...#/#...#/#...#",
  o = "...../...../.###./#...#/#...#/#...#/.###.", p = "...../...../####./#...#/#...#/####./#..../#....",
  q = "...../...../.####/#...#/#...#/.####/....#/....#", r = "..../..../#.##/##../#.../#.../#...",
  s = "...../...../.####/#..../.###./....#/####.", t = ".#../.#../###./.#../.#../.#../..##",
  u = "...../...../#...#/#...#/#...#/#...#/.####", v = "...../...../#...#/#...#/#...#/.#.#./..#..",
  w = "...../...../#...#/#...#/#.#.#/#.#.#/.#.#.", x = "...../...../#...#/.#.#./..#../.#.#./#...#",
  y = "...../...../#...#/#...#/#...#/.####/....#/.###.", z = "...../...../#####/...#./..#../.#.../#####",
  ["0"] = ".###./#...#/#..##/#.#.#/##..#/#...#/.###.", ["1"] = "..#../.##../..#../..#../..#../..#../.###.",
  ["2"] = ".###./#...#/....#/...#./..#../.#.../#####", ["3"] = ".###./#...#/....#/..##./....#/#...#/.###.",
  ["4"] = "...#./..##./.#.#./#..#./#####/...#./...#.", ["5"] = "#####/#..../####./....#/....#/#...#/.###.",
  ["6"] = ".###./#..../#..../####./#...#/#...#/.###.", ["7"] = "#####/....#/...#./..#../.#.../.#.../.#...",
  ["8"] = ".###./#...#/#...#/.###./#...#/#...#/.###.", ["9"] = ".###./#...#/#...#/.####/....#/....#/.###.",
  ["."] = "../../../../../##/##", [","] = "../../../../../.#/.#/#.", [":"] = "../##/##/../../##/##",
  ["/"] = "....#/...#./...#./..#../.#.../.#.../#....", ["~"] = "...../..#../...../#####/...../..#../.....",
  ["*"] = "...../#...#/.#.#./..#../.#.#./#...#/.....", ["="] = "...../...../#####/...../#####/...../.....",
  ["-"] = "..../..../..../####/..../..../....", ["+"] = "...../..#../..#../#####/..#../..#../.....",
  ["("] = ".#/#./#./#./#./#./.#", [")"] = "#./.#/.#/.#/.#/.#/#.",
  ["?"] = ".###./#...#/....#/...#./..#../...../..#..", ["!"] = "#/#/#/#/#/./#",
  [">"] = "...../..#../...#./#####/...#./..#../.....", ["<"] = "...../..#../.#.../#####/.#.../..#../.....",
  ["'"] = "#/#/./././.",
}
local ROWS = {}
for ch, spec in pairs(F) do
  local rows = {}
  for row in spec:gmatch("[^/]+") do rows[#rows + 1] = row end
  ROWS[ch] = rows
end
local function TW(str, sc)
  sc = sc or 1
  local w = 0
  for q = 1, #str do
    local ch = str:sub(q, q)
    w = w + (ch == " " and 3 or (#ROWS[ch][1] + 1)) * sc
  end
  return w - sc
end
local function T(x, y, str, c, sc)
  sc = sc or 1
  for q = 1, #str do
    local ch = str:sub(q, q)
    if ch == " " then
      x = x + 3 * sc
    else
      local rows = ROWS[ch]
      if not rows then error("no glyph for " .. ch) end
      for j, row in ipairs(rows) do
        for i2 = 1, #row do
          if row:sub(i2, i2) == "#" then R(x + (i2 - 1) * sc, y + (j - 1) * sc, sc, sc, c) end
        end
      end
      x = x + (#rows[1] + 1) * sc
    end
  end
  return x
end
local function TC(cx, y, str, c, sc) T(math.floor(cx - TW(str, sc) / 2 + 0.5), y, str, c, sc) end
local function TR(xr, y, str, c, sc) T(xr - TW(str, sc), y, str, c, sc) end
local function tag(x, y, str, bg, fg, sc)
  sc = sc or 1
  local w, h = TW(str, sc) + 8, 7 * sc + 6
  RR(x, y, w, h, bg); T(x + 4, y + 3, str, fg, sc)
  return w
end
local function up(x, y, n, c) V(x, y, n, c); V(x + 1, y, n, c); P(x - 1, y + 1, c); P(x + 2, y + 1, c); P(x - 2, y + 2, c); P(x + 3, y + 2, c); P(x - 1, y + 2, c); P(x + 2, y + 2, c) end
local function right(x, y, n, c) H(x, y, n, c); H(x, y + 1, n, c); for q = 1, 3 do V(x + n - q, y - q, 2 * q + 2, c) end end

local function save(name, scale)
  local spr = Sprite(W, Hh, ColorMode.RGB)
  spr.cels[1].image = img
  spr:saveAs(app.fs.joinPath(OUT, name .. ".aseprite"))
  spr:close()
  local big = Image(W * scale, Hh * scale, ColorMode.RGB)
  for y = 0, Hh - 1 do for x = 0, W - 1 do
    local px = img:getPixel(x, y)
    for yy = 0, scale - 1 do for xx = 0, scale - 1 do big:drawPixel(x * scale + xx, y * scale + yy, px) end end
  end end
  local out = Sprite(W * scale, Hh * scale, ColorMode.RGB)
  out.cels[1].image = big
  out:saveCopyAs(app.fs.joinPath(OUT, name .. ".png"))
  out:close()
end

-- Cal, the calculator mascot (the same drawing as the chapter 1 badge)
local function cal(ox, oy)
  R(ox + 8, oy + 3, 16, 23, "n")
  P(ox + 8, oy + 3, "."); P(ox + 23, oy + 3, "."); P(ox + 8, oy + 25, "."); P(ox + 23, oy + 25, ".")
  H(ox + 9, oy + 4, 14, "b"); R(ox + 10, oy + 6, 12, 7, "l")
  R(ox + 13, oy + 8, 2, 2, "k"); R(ox + 18, oy + 8, 2, 2, "k"); P(ox + 13, oy + 8, "w"); P(ox + 18, oy + 8, "w")
  P(ox + 14, oy + 11, "k"); H(ox + 15, oy + 11, 2, "k"); P(ox + 17, oy + 11, "k")
  for row = 0, 2 do for col = 0, 2 do
    R(ox + 10 + col * 4, oy + 15 + row * 3, 3, 2, (col == 2 and row == 2) and "o" or (col == 2 and "r" or "c"))
  end end
  R(ox + 11, oy + 26, 3, 3, "n"); R(ox + 18, oy + 26, 3, 3, "n"); R(ox + 10, oy + 29, 4, 1, "r"); R(ox + 18, oy + 29, 4, 1, "r")
  L(ox + 7, oy + 15, ox + 4, oy + 10, "n"); L(ox + 6, oy + 15, ox + 3, oy + 10, "n"); R(ox + 2, oy + 8, 3, 3, "c")
  R(ox + 24, oy + 14, 3, 2, "n"); R(ox + 26, oy + 16, 2, 3, "n"); R(ox + 26, oy + 19, 3, 2, "c")
end

-- ------------------------------------------------------------------ a syringe drawn to scale
-- o.x0, o.y: where the zero line meets the top of the barrel. o.n ticks, o.px pixels for each tick.
-- o.dose is in ticks. Returns the x of the dose line.
local function syringe(o)
  local x0, y, h, len = o.x0, o.y, o.h or 22, o.n * o.px
  local xe = x0 + len + 10                                  -- the open end of the barrel
  local mid = y + math.floor(h / 2)
  local xd = x0 + o.dose * o.px
  R(x0 - 3, y, xe - x0 + 3, h, "i")                         -- glass
  R(x0 - 6, y + 3, 3, h - 6, "i"); R(x0 - 9, y + 6, 3, h - 12, "i")   -- shoulder
  R(x0 - 15, mid - 3, 6, 6, o.hub or "n")                   -- needle hub
  if o.needle ~= false then H(x0 - 15 - (o.nl or 24), mid - 1, o.nl or 24, "m"); H(x0 - 15 - (o.nl or 24), mid, (o.nl or 24), "d") end
  R(xe, y - 6, 3, h + 12, "i")                              -- finger flange
  R(x0 - 9, y + 6, xd - x0 + 9, h - 12, o.liquid or "s")    -- liquid, tip to stopper
  R(x0 - 6, y + 3, xd - x0 + 6, h - 6, o.liquid or "s"); R(x0 - 3, y + 1, xd - x0 + 3, h - 2, o.liquid or "s")
  H(x0 - 2, y + h - 4, xd - x0 + 1, "w")
  R(xd, y + 1, 6, h - 2, "k"); V(xd + 2, y + 1, h - 2, "d"); V(xd + 4, y + 1, h - 2, "d")   -- rubber stopper
  R(xd + 6, mid - 2, xe - xd - 6 + 17, 4, o.rod or "g"); H(xd + 6, mid - 2, xe - xd - 6 + 17, "w")
  R(xe + 17, y - 4, 4, h + 8, o.rod or "g")                 -- thumb rest
  return function()                                         -- call this after outline()
  for t = 0, o.n do                                         -- the markings
    local n2 = 3
    if t % o.major == 0 then n2 = 9 elseif o.half and t % o.half == 0 then n2 = 6 end
    V(x0 + t * o.px, y, n2, "n")
  end
  for _, lab in ipairs(o.labels) do TC(x0 + lab[1] * o.px, y - 11, lab[2], "n") end
  V(xd, y - 1, h + 2, "r")                                  -- the dose line: the front edge of the stopper
  return xd
  end
end

-- ================================================================== Figure 1.1: type left to right
begin(288, 152)
RR(18, 10, 114, 132, "n"); V(19, 12, 128, "b"); H(20, 11, 110, "b"); R(130, 14, 2, 126, "k"); R(22, 140, 108, 2, "k")
R(27, 18, 96, 28, "k"); R(29, 20, 92, 24, "l"); H(29, 20, 92, "w")
local keysRows = { { "7", "8", "9", "~" }, { "4", "5", "6", "*" }, { "1", "2", "3", "-" }, { "0", ".", "=", "+" } }
local order = { ["7"] = 1, ["5"] = 2, ["~"] = 3, ["8"] = 4, ["0"] = 5, ["*"] = 6, ["2"] = 7, ["="] = 8 }
local keyAt = {}
for r2, row in ipairs(keysRows) do
  for c2, key in ipairs(row) do
    local kx, ky = 27 + (c2 - 1) * 25, 54 + (r2 - 1) * 21
    local bg, fg = "c", "k"
    if c2 == 4 then bg, fg = "r", "w" end
    if key == "=" then bg, fg = "o", "k" end
    RR(kx, ky, 21, 17, bg); H(kx + 1, ky + 15, 19, (bg == "c") and "g" or "k"); H(kx + 1, ky + 16, 19, "k")
    keyAt[key] = { kx, ky, fg }
  end
end
outline()
for key, at in pairs(keyAt) do TC(at[1] + 10, at[2] + 4, key, at[3]) end
TR(117, 25, "1.875", "k", 2)
for key, num in pairs(order) do                             -- the order the keys are pressed
  local at = keyAt[key]
  C(at[1] + 21, at[2], 5, "y"); TC(at[1] + 22, at[2] - 3, tostring(num), "k")
end
T(144, 14, "The formula says:", "n")
T(144, 28, "75 ~ 80 * 2 =", "r", 2)
T(144, 52, "Press the keys in the", "k"); T(144, 62, "same order, 1 to 8.", "k")
C(148, 82, 5, "y"); TC(149, 79, "8", "k"); T(156, 79, "Press = once,", "k"); T(156, 89, "at the end.", "k")
T(144, 106, "Then read the screen:", "k")
tag(144, 118, "1.875", "l", "k", 2)
paper()
save("fig_ch01_keys", 4)

-- ================================================================== Figure 2.1: the unit stairs
begin(288, 150)
local units = { "kg", "g", "mg", "mcg" }
for q = 0, 3 do
  local sx, sy = 14 + q * 66, 40 + q * 20
  R(sx, sy, 66, 140 - sy, "b"); H(sx, sy, 66, "s"); H(sx, sy + 1, 66, "s")
  for yy = sy + 6, 138, 6 do H(sx + 2, yy, 62, "n") end     -- brick lines
  for yy = sy + 6, 132, 12 do V(sx + 20, yy, 6, "n"); V(sx + 48, yy + 6, 6, "n") end
end
R(8, 140, 272, 4, "G")
local scene = img
begin(34, 34); cal(1, 1); outline()
local sticker = img
img, W, Hh = scene, 288, 150
outline()
for y = 0, 33 do for x = 0, 33 do
  local px = sticker:getPixel(x, y)
  if pc.rgbaA(px) > 0 then img:drawPixel(28 + x, 8 + y, px) end
end end
for q = 0, 3 do
  local sx, sy = 14 + q * 66, 40 + q * 20
  local wd = TW(units[q + 1], 2) + 10
  R(sx + 33 - math.floor(wd / 2), sy + 9, wd, 20, "n"); TC(sx + 33, sy + 12, units[q + 1], "w", 2)
end
for q = 0, 2 do                                             -- one arrow down for each step
  local ax, ay = 14 + (q + 1) * 66 + 6, 40 + q * 20 + 4
  L(ax, ay - 8, ax + 12, ay + 10, "r"); L(ax + 1, ay - 8, ax + 13, ay + 10, "r")
  H(ax + 8, ay + 10, 6, "r"); V(ax + 13, ay + 5, 6, "r")
  T(ax + 20, ay - 4, "* 1000", "r")
end
T(150, 10, "Down a step:", "k"); T(224, 10, "* 1000", "r")
T(150, 22, "Up a step:", "k"); T(224, 22, "~ 1000", "G")
paper()
save("fig_ch02_stairs", 4)

-- ================================================================== Figure 3.1: reading a label
begin(288, 172)
R(44, 8, 56, 16, "c"); for xx = 47, 97, 4 do V(xx, 9, 14, "g") end; H(44, 22, 56, "g")
R(52, 24, 40, 6, "o"); R(18, 30, 108, 134, "o"); P(18, 30, "."); P(125, 30, "."); P(18, 163, "."); P(125, 163, ".")
R(20, 32, 4, 130, "y"); R(120, 32, 4, 130, "t")
R(18, 46, 108, 102, "w"); H(18, 46, 108, "r"); H(18, 47, 108, "r"); H(18, 48, 108, "r")
outline()
T(24, 54, "AMOXICILLIN", "n")
T(24, 66, "oral suspension", "d")
R(22, 78, 78, 13, "y"); T(25, 81, "250 mg/5 mL", "k")
T(24, 98, "150 mL", "k")
H(24, 110, 96, "g")
T(24, 114, "DIN 0XXXXXXX", "d"); T(24, 124, "Lot XXXX", "d"); T(24, 134, "EXP YYYY-MM", "d")
local function lead(y, x2) H(104, y, x2 - 104, "r"); V(x2, y - 1, 3, "r") end
H(92, 57, 46, "d"); T(142, 50, "Drug name. Match it", "k"); T(142, 60, "to the order.", "k")
lead(84, 138)
T(142, 76, "The strength:", "k")
tag(142, 86, "H = 250 mg", "r", "w"); tag(212, 86, "Q = 5 mL", "r", "w")
H(64, 101, 74, "d")
T(142, 104, "The whole bottle.", "k"); T(142, 114, "It is NOT Q.", "r")
H(98, 137, 40, "d"); T(142, 130, "Do not give it", "k"); T(142, 140, "after this date.", "k")
T(142, 156, "Read the slash as 'in'.", "d")
paper()
save("fig_ch03_label", 4)

-- ================================================================== Figure 5.1: 10 mL in a medicine cup
begin(288, 160)
local function cupEdge(y) return 26 + math.floor((y - 22) * 14 / 112 + 0.5) end   -- left edge at height y
for y = 22, 134 do
  local xl = cupEdge(y)
  H(xl, y, 142 - xl - (xl - 26), y >= 96 and "a" or "i")
end
for y = 96, 98 do local xl = cupEdge(y); H(xl, y, 142 - xl - (xl - 26), "o") end
R(22, 18, 124, 4, "i"); H(22, 18, 124, "w")
R(40, 135, 88, 3, "i")
V(32, 26, 60, "w"); V(33, 26, 60, "w"); H(48, 128, 30, "w")
outline()
for q = 1, 6 do                                             -- a line every 5 mL, 16 pixels apart
  local y = 128 - q * 16
  local xr = 142 - (cupEdge(y) - 26) - 1
  H(xr - 26, y, 26, "n"); H(xr - 26, y + 1, 26, "n")
  TR(xr - 30, y - 8, tostring(q * 5) .. " mL", q == 2 and "r" or "n")
  if q < 6 then local y2 = y - 8; local xr2 = 142 - (cupEdge(y2) - 26) - 1; H(xr2 - 12, y2, 12, "n") end
end
right(4, 95, 18, "r")
T(160, 12, "The order says:", "d"); T(160, 22, "amoxicillin 500 mg", "k")
T(160, 38, "The label says:", "d"); T(160, 48, "250 mg/5 mL", "k")
T(160, 66, "500 ~ 250 * 5 = 10", "r")
tag(160, 80, "Give 10 mL", "G", "w", 2)
T(160, 112, "Put the cup on a flat", "k"); T(160, 122, "surface. Read the line", "k"); T(160, 132, "at eye level.", "k")
paper()
save("fig_ch05_cup", 4)

-- ================================================================== Figure 6.1: two syringes, two ways to round
begin(288, 184)
local labs1 = {}
for q = 1, 10 do labs1[#labs1 + 1] = { q * 10, q == 10 and "1.0" or ("0." .. q) } end
local labs3 = { { 5, "0.5" }, { 10, "1" }, { 15, "1.5" }, { 20, "2" }, { 25, "2.5" }, { 30, "3" } }
local marksA = syringe({ x0 = 48, y = 38, n = 100, px = 2, major = 10, half = 5, dose = 40, labels = labs1, nl = 22 })
local marksB = syringe({ x0 = 48, y = 130, n = 30, px = 6, major = 5, dose = 19, labels = labs3, nl = 22 })
outline()
local xa, xb = marksA(), marksB()
T(10, 8, "1 mL syringe: a line every 0.01 mL", "k")
T(34, 27, "mL", "n")
up(xa, 64, 12, "r"); tag(xa - 18, 76, "0.4 mL", "r", "w")
T(xa + 30, 70, "4 mg from 10 mg/mL", "d"); T(xa + 30, 80, "4 ~ 10 * 1 = 0.4", "k")
H(8, 94, 272, "g")
T(10, 100, "3 mL syringe: a line every 0.1 mL", "k")
T(34, 119, "mL", "n")
up(xb, 156, 12, "r"); tag(xb - 18, 168, "1.9 mL", "r", "w")
T(14, 162, "75 mg from 80 mg/2 mL", "d"); T(14, 172, "75 ~ 80 * 2 = 1.875", "k")
T(xb + 30, 172, "rounds to 1.9", "r")
paper()
save("fig_ch06_syringes", 4)

-- ================================================================== Figure 7.1: mix first
begin(288, 168)
local function vial(x, y, level, powder, cap)
  R(x + 8, y, 28, 6, cap or "r"); H(x + 9, y, 26, "p"); R(x + 11, y + 6, 22, 5, "m")
  R(x + 4, y + 11, 36, 4, "i"); R(x, y + 15, 44, 62, "i"); P(x, y + 15, "."); P(x + 43, y + 15, "."); P(x, y + 76, "."); P(x + 43, y + 76, ".")
  if level > 0 then R(x + 1, y + 76 - level, 42, level, "s"); H(x + 1, y + 76 - level, 42, "w") end
  if powder then
    R(x + 1, y + 64, 42, 12, "c")
    for q = 0, 6 do P(x + 3 + q * 6, y + 63, "c"); P(x + 5 + q * 6, y + 67 + (q % 3) * 2, "g"); P(x + 2 + q * 6, y + 72 - (q % 2) * 3, "g") end
  end
  V(x + 3, y + 18, 40, "w")
end
vial(26, 44, 0, true)
vial(214, 44, 50, false)
vial(122, 60, 22, true)
-- the syringe of sterile water going into the middle vial
R(139, 8, 10, 34, "i"); R(140, 22, 8, 20, "s"); R(140, 19, 8, 3, "k"); R(142, 4, 4, 15, "g"); R(138, 2, 12, 3, "g")
R(136, 40, 16, 2, "i"); R(142, 42, 4, 5, "n"); V(143, 47, 22, "m"); V(144, 47, 22, "d")
drop(144, 86, "s")
outline()
R(27, 76, 42, 20, "w"); TC(48, 82, "1 g", "k", 1)
R(215, 70, 42, 22, "w"); TC(236, 72, "100", "k"); TC(236, 82, "mg/mL", "k")
right(82, 84, 26, "d"); right(176, 84, 26, "d")
C(14, 14, 6, "n"); TC(15, 11, "1", "w"); T(24, 11, "Powder", "k")
C(112, 14, 6, "n"); TC(113, 11, "2", "w")
C(202, 14, 6, "n"); TC(203, 11, "3", "w"); T(212, 11, "Mixed", "k")
T(10, 128, "In the vial.", "d"); T(10, 138, "It is not H.", "r")
T(104, 140, "Add 9.6 mL of", "k"); T(104, 149, "sterile water.", "k"); T(104, 158, "It is not Q.", "r")
T(196, 128, "Final strength:", "d")
tag(196, 138, "H = 100 mg", "r", "w"); tag(196, 152, "Q = 1 mL", "r", "w")
paper()
save("fig_ch07_mix", 4)

-- ================================================================== Figure 10.1: the pump needs mL/h
begin(288, 176)
R(10, 4, 3, 166, "m"); R(4, 168, 15, 4, "d"); H(10, 8, 30, "m"); H(10, 9, 30, "m"); V(38, 8, 6, "m")
RR(18, 14, 56, 74, "i"); R(20, 40, 52, 46, "s"); H(20, 40, 52, "w"); R(36, 10, 8, 4, "i"); P(39, 11, "."); P(40, 11, ".")
V(22, 18, 20, "w")
R(40, 88, 6, 5, "n"); R(39, 93, 8, 3, "n"); R(38, 96, 10, 16, "i"); R(39, 105, 8, 7, "s"); drop(43, 97, "s"); R(39, 112, 8, 2, "n")
V(42, 114, 40, "s"); V(43, 114, 40, "s"); H(42, 154, 62, "s"); H(42, 155, 62, "s")
RR(100, 30, 108, 132, "g"); H(102, 31, 104, "w"); V(206, 34, 126, "d"); R(104, 160, 100, 2, "d")
R(108, 38, 92, 50, "k"); R(110, 40, 88, 46, "n")
for r2 = 0, 3 do for c2 = 0, 2 do RR(110 + c2 * 20, 96 + r2 * 15, 17, 12, "c") end end
RR(172, 96, 28, 18, "G"); RR(172, 118, 28, 18, "r"); RR(172, 140, 28, 14, "c")
H(208, 150, 60, "s"); H(208, 151, 60, "s")
outline()
R(24, 46, 44, 30, "w"); TC(46, 49, "Normal", "n"); TC(46, 58, "saline", "n"); TC(46, 67, "1000 mL", "k")
T(114, 43, "RATE", "l"); TR(194, 43, "mL/h", "l")
TR(194, 53, "125", "l", 2)
H(112, 71, 84, "b"); T(114, 75, "VOLUME", "s"); TR(194, 75, "1000 mL", "s")
local pad = { "1", "2", "3", "4", "5", "6", "7", "8", "9", ".", "0", "<" }
for q, key in ipairs(pad) do TC(118 + ((q - 1) % 3) * 20, 98 + math.floor((q - 1) / 3) * 15 + 1, key, "k") end
TC(186, 102, "RUN", "w"); TC(186, 124, "STOP", "w"); TC(186, 144, "RATE", "k")
right(256, 150, 20, "s"); TR(280, 160, "To the patient", "d")
T(216, 30, "The order:", "d"); T(216, 40, "1000 mL", "k"); T(216, 50, "over 8 hours", "k")
T(216, 68, "mL ~ hours", "r"); T(216, 78, "= mL/h", "r")
T(216, 96, "1000 ~ 8", "k"); tag(214, 106, "= 125", "G", "w", 2)
paper()
save("fig_ch10_pump", 4)

-- ================================================================== Figure 11.1: drops, and the drop factor
begin(288, 176)
local function chamber(x, micro)
  R(x + 17, 20, 6, 12, "m"); R(x + 8, 32, 24, 5, "n")
  R(x + 6, 37, 28, 62, "i"); R(x + 7, 76, 26, 23, "s"); H(x + 7, 76, 26, "w"); V(x + 9, 40, 30, "w")
  if micro then
    V(x + 19, 37, 12, "m"); V(x + 20, 37, 12, "d"); P(x + 20, 50, "s"); P(x + 20, 51, "s"); P(x + 19, 51, "s"); P(x + 20, 60, "s"); P(x + 20, 68, "s")
  else
    R(x + 17, 37, 6, 5, "n"); drop(x + 20, 43, "s"); R(x + 18, 46, 5, 4, "s"); drop(x + 20, 60, "s")
  end
  R(x + 8, 99, 24, 5, "n"); R(x + 18, 104, 4, 66, "s")
  RR(x + 8, 122, 24, 22, "r"); C(x + 22, 133, 6, "c"); C(x + 22, 133, 2, "d"); H(x + 10, 123, 20, "p")
end
chamber(14, false); chamber(234, true)
-- a watch in the middle
C(144, 96, 20, "n"); C(144, 96, 17, "w"); R(141, 70, 6, 6, "m"); R(139, 67, 10, 3, "d")
outline()
for q = 0, 11 do
  local an = q * math.pi / 6
  P(144 + math.sin(an) * 14.5, 96 - math.cos(an) * 14.5, "n")
end
L(144, 96, 144, 84, "k"); L(144, 96, 153, 101, "r"); C(144, 96, 1, "k")
TC(144, 122, "Count the drops", "k"); TC(144, 132, "for one minute.", "k")
T(62, 26, "MACRODRIP", "n"); T(62, 38, "10, 15 or 20", "k"); T(62, 48, "drops/mL", "k"); T(62, 60, "Big drops", "d")
TR(230, 26, "MICRODRIP", "n"); TR(230, 38, "60 drops/mL", "k"); TR(230, 50, "Tiny drops", "d")
T(52, 128, "Roller", "d"); T(52, 138, "clamp", "d"); TR(236, 128, "Roller", "d"); TR(236, 138, "clamp", "d")
TC(144, 8, "The drop factor is on the tubing package.", "r")
TC(144, 152, "mL * drop factor ~ minutes", "r"); TC(144, 162, "= drops/min", "r")
paper()
save("fig_ch11_drip", 4)

-- ================================================================== Figure 12.1: an insulin syringe is marked in units
begin(288, 112)
local labsI = {}
for q = 1, 6 do labsI[#labsI + 1] = { q * 5, tostring(q * 5) } end
local marksI = syringe({ x0 = 52, y = 40, n = 30, px = 6, major = 5, dose = 6, labels = labsI, hub = "o", rod = "o", nl = 14, h = 18 })
outline()
local xi = marksI()
T(10, 8, "0.3 mL insulin syringe: a line every 1 unit", "k")
T(16, 29, "units", "n")
up(xi, 62, 12, "r"); tag(xi - 20, 74, "6 units", "r", "w")
T(xi + 34, 70, "The order says 6 units.", "d")
T(xi + 34, 80, "Draw up to the 6 line. No math.", "k")
T(10, 98, "Never use a mL syringe for insulin.", "r")
paper()
save("fig_ch12_insulin", 4)

-- Cal as a sticker with its own outline, to stamp onto a finished scene
local function calSticker()
  local keep, kw, kh = img, W, Hh
  begin(34, 34); cal(1, 1); outline()
  local st = img
  img, W, Hh = keep, kw, kh
  return st
end
local function stamp(st, x, y)
  for yy = 0, st.height - 1 do for xx = 0, st.width - 1 do
    local px = st:getPixel(xx, yy)
    if pc.rgbaA(px) > 0 and x + xx >= 0 and y + yy >= 0 and x + xx < W and y + yy < Hh then img:drawPixel(x + xx, y + yy, px) end
  end end
end

-- ================================================================== Figure 4.1: where D, H and Q come from
begin(288, 194)
R(10, 10, 120, 62, "w"); R(10, 10, 120, 11, "n")                       -- the order
R(40, 82, 60, 12, "n"); for xx = 43, 97, 4 do V(xx, 83, 10, "b") end   -- bottle cap
R(46, 94, 48, 4, "g")
RR(16, 98, 108, 66, "i"); R(16, 108, 108, 46, "w"); R(16, 108, 108, 3, "b"); V(19, 156, 6, "w")
C(238, 178, 8, "w"); C(260, 178, 8, "w")                                -- two tablets
outline()
H(232, 178, 13, "g"); H(254, 178, 13, "g"); P(235, 173, "g"); P(257, 173, "g")
T(14, 12, "THE ORDER", "w")
T(14, 26, "acetaminophen", "k")
R(12, 37, 54, 13, "y"); T(15, 40, "650 mg PO", "k")
T(14, 51, "every 6 hours", "d")
T(14, 61, "as needed for pain", "d")
T(22, 115, "ACETAMINOPHEN", "n")
R(20, 126, 78, 13, "y"); T(23, 129, "325 mg tablets", "k")
T(22, 143, "100 tablets", "d")
T(142, 12, "From the order:", "d")
H(66, 43, 76, "r"); H(66, 44, 76, "r")
tag(142, 37, "D = 650 mg", "r", "w")
T(142, 98, "From the label:", "d")
H(98, 132, 40, "r"); H(98, 133, 40, "r"); V(138, 116, 24, "r"); V(139, 116, 24, "r"); H(138, 116, 4, "r"); H(138, 117, 4, "r"); H(138, 138, 4, "r"); H(138, 139, 4, "r")
tag(142, 110, "H = 325 mg", "r", "w")
tag(142, 132, "Q = 1 tablet", "r", "w")
T(10, 174, "D ~ H * Q", "d"); T(74, 174, "650 ~ 325 * 1 = 2", "r")
tag(142, 154, "Give 2 tablets", "G", "w")
paper()
save("fig_ch04_dhq", 4)

-- ================================================================== Figure 8.1: a dose for each kilogram
begin(288, 172)
RR(14, 126, 96, 22, "g"); R(18, 148, 10, 4, "d"); R(96, 148, 10, 4, "d"); H(16, 127, 92, "w")   -- the scale
R(38, 131, 48, 13, "k")
C(62, 60, 10, "e"); R(52, 49, 21, 6, "t"); R(51, 53, 3, 8, "t"); R(70, 53, 3, 6, "t")          -- a child
RR(50, 72, 24, 28, "s"); R(44, 74, 6, 18, "s"); R(74, 74, 6, 18, "s"); R(44, 92, 6, 5, "e"); R(74, 92, 6, 5, "e")
R(52, 100, 9, 22, "n"); R(63, 100, 9, 22, "n"); R(50, 122, 11, 4, "r"); R(63, 122, 11, 4, "r")
for q = 0, 19 do                                                        -- 20 blocks, one for each kg
  local bx, by = 122 + (q % 10) * 16, 26 + math.floor(q / 10) * 18
  RR(bx, by, 14, 14, "b"); R(bx + 4, by + 5, 6, 4, "w"); H(bx + 1, by + 1, 12, "s")
end
outline()
R(58, 58, 2, 2, "k"); R(65, 58, 2, 2, "k"); H(59, 64, 6, "r"); P(58, 63, "r"); P(65, 63, "r")
TC(62, 134, "20.0 kg", "l")
T(14, 10, "The chart: 20 kg", "k")
T(122, 10, "The order: 15 mg/kg", "k")
T(122, 66, "20 kg = 20 blocks of 15 mg", "d")
T(122, 82, "kg * dose per kg", "r")
T(122, 96, "20 * 15 =", "k", 2); tag(222, 93, "300 mg", "G", "w")
H(122, 120, 158, "g")
T(122, 128, "Weight in pounds? Fix it", "k"); T(122, 138, "first:", "k"); T(152, 138, "154 lb ~ 2.2 = 70 kg", "r")
T(14, 158, "Kilograms only.", "r")
paper()
save("fig_ch08_weight", 4)

-- ================================================================== Figure 9.1: is the order inside the range?
begin(288, 166)
-- o.x0: zero. o.s: pixels for each mg. o.max, o.lo, o.hi, o.order in mg.
local function rangeBar(o)
  local y, x0, s = o.y, o.x0, o.s
  R(x0, y, o.max * s, 13, "g")
  R(x0 + o.lo * s, y, (o.hi - o.lo) * s, 13, "l")
  R(x0 + o.hi * s, y, (o.max - o.hi) * s, 13, "p")
  return function()
    H(x0 + o.lo * s, y, (o.hi - o.lo) * s, "G"); H(x0 + o.lo * s, y + 12, (o.hi - o.lo) * s, "G")
    for _, t in ipairs(o.ticks) do
      V(x0 + t * s, y + 13, 4, "k")
      if t == o.max then TR(x0 + t * s + 5, y + 19, tostring(t) .. " mg", "d")
      else TC(x0 + t * s, y + 19, tostring(t), (t == o.lo or t == o.hi) and "G" or "d") end
    end
    local xo = math.floor(x0 + o.order * s)
    V(xo, y - 2, 17, o.bad and "r" or "n"); V(xo + 1, y - 2, 17, o.bad and "r" or "n")
    return xo
  end
end
local barA = rangeBar({ y = 38, x0 = 20, s = 0.6, max = 400, lo = 200, hi = 300, order = 250, ticks = { 0, 100, 200, 300, 400 } })
local barB = rangeBar({ y = 118, x0 = 20, s = 1, max = 240, lo = 60, hi = 120, order = 200, ticks = { 0, 60, 120, 180, 240 }, bad = true })
outline()
local xoa, xob = barA(), barB()
T(10, 8, "20 kg. Reference: 10 to 15 mg/kg each dose.", "k")
TR(146, 26, "20 * 10 = 200", "G"); T(196, 26, "20 * 15 = 300", "G")
tag(xoa - 40, 68, "Order: 250 mg", "n", "w"); tag(xoa + 46, 68, "Safe", "G", "w")
T(10, 71, "Inside the range.", "d")
H(8, 88, 272, "g")
T(10, 94, "12 kg. Reference: 5 to 10 mg/kg each dose.", "k")
TR(84, 106, "12 * 5 = 60", "G"); T(136, 106, "12 * 10 = 120", "G")
tag(xob - 76, 148, "Order: 200 mg", "r", "w")
T(10, 147, "Above the range.", "d"); T(10, 156, "Do not give it.", "r")
paper()
save("fig_ch09_range", 4)

-- ================================================================== Figure 13.1: H and Q are the whole bag
begin(288, 178)
R(4, 4, 3, 170, "m"); R(0, 172, 12, 4, "d"); H(4, 8, 58, "m"); H(4, 9, 58, "m"); V(60, 8, 6, "m")
RR(12, 14, 96, 106, "i"); R(14, 30, 92, 88, "s"); H(14, 30, 92, "w"); R(56, 10, 8, 4, "i"); V(16, 18, 30, "w")
R(18, 38, 84, 60, "w")
R(57, 120, 6, 5, "n"); V(59, 125, 12, "s"); V(60, 125, 12, "s")
RR(18, 136, 90, 36, "g"); H(20, 137, 86, "w"); R(24, 141, 54, 26, "k"); R(26, 143, 50, 22, "n")
RR(84, 141, 18, 11, "G"); RR(84, 156, 18, 11, "r")
outline()
TC(60, 42, "HEPARIN", "n")
R(26, 53, 68, 12, "y"); TC(60, 56, "25 000 units", "k")
TC(60, 68, "in", "d")
R(38, 78, 44, 12, "y"); TC(60, 81, "500 mL", "k")
T(29, 146, "24", "l", 2); T(54, 153, "mL/h", "l")
T(124, 10, "The order:", "d"); T(124, 20, "heparin 1200 units/h", "k")
tag(124, 31, "D = 1200 units", "r", "w"); T(214, 34, "each hour", "d")
H(94, 58, 30, "r"); H(94, 59, 30, "r")
tag(124, 52, "H = 25 000 units", "r", "w")
H(82, 83, 42, "r"); H(82, 84, 42, "r")
tag(124, 77, "Q = 500 mL", "r", "w")
T(194, 80, "the whole bag", "d")
T(124, 100, "D ~ H * Q = mL/h", "d")
T(124, 112, "1200 ~ 25000 * 500", "r")
tag(124, 123, "= 24 mL/h", "G", "w", 2)
T(124, 152, "Check it backwards:", "d"); T(124, 162, "24 ~ 500 * 25000 = 1200", "k")
paper()
save("fig_ch13_heparin", 4)

-- ================================================================== Figure 14.1: intake, output and the balance
begin(288, 202)
-- 2 pixels for each 25 mL. Segments are listed from the bottom up.
local function cylinder(x, segs)
  R(x, 18, 46, 158, "i"); R(x - 4, 176, 54, 4, "m"); R(x - 2, 16, 50, 3, "i")
  local y, mids = 176, {}
  for _, sg in ipairs(segs) do
    local hgt = math.floor(sg[1] / 12.5 + 0.5)
    R(x + 2, y - hgt, 42, hgt, sg[2]); H(x + 2, y - hgt, 42, "w")
    mids[#mids + 1] = y - math.floor(hgt / 2)
    y = y - hgt
  end
  return function()
    for q = 1, 19 do V(x + 46, 176 - q * 8, 1, "k"); H(x + 2, 176 - q * 8, (q % 5 == 0) and 9 or 4, "n") end
    for q, sg in ipairs(segs) do
      local ly = mids[q] - 3
      if sg[4] then ly = sg[4] end
      H(x + 47, ly + 3, 4, "d"); T(x + 54, ly, sg[3], "k")
    end
  end
end
local cin = cylinder(14, { { 550, "a", "Breakfast" }, { 400, "e", "Drinks 400" }, { 800, "s", "IV fluid 800" }, { 100, "b", "Antibiotic 100", 26 } })
local cout = cylinder(150, { { 450, "y", "Urine 450" }, { 500, "o", "Urine 500" }, { 350, "y", "Urine 350" }, { 150, "l", "Emesis 150", 63 }, { 80, "p", "Drain 80", 52 } })
outline()
cin(); cout()
T(68, 161, "drinks 550", "k")
T(14, 5, "INTAKE", "n"); T(150, 5, "OUTPUT", "n")
tag(14, 185, "1850 mL", "n", "w"); tag(150, 185, "1530 mL", "n", "w")
T(72, 188, "in", "d"); T(208, 188, "out", "d")
T(203, 6, "Intake - output", "d")
T(203, 17, "1850 - 1530", "k")
tag(203, 28, "= +320 mL", "G", "w")
paper()
save("fig_ch14_balance", 4)

-- ================================================================== Figure 15.1: the Survival Test, three parts
begin(288, 154)
for y = 20, 129 do                                                      -- the mountain
  local hw = math.floor((y - 20) * 0.7)
  H(100 - hw, y, hw * 2 + 1, y < 38 and "w" or "b")
  if y >= 38 then H(100 + math.floor(hw * 0.35), y, hw - math.floor(hw * 0.35) + 1, "n") end
end
for q = 0, 5 do P(88 + q * 4, 38 + (q % 2), "w"); P(90 + q * 4, 39, "w") end
R(8, 130, 272, 6, "G"); for xx = 10, 276, 7 do P(xx, 131 + (xx % 3), "l") end
local function tree(x) R(x + 3, 124, 2, 6, "t"); for q = 0, 4 do H(x + 4 - q, 112 + q * 3, q * 2 + 1, "G"); H(x + 4 - q, 113 + q * 3, q * 2 + 1, "G") end end
tree(156); tree(168)
local trail = { { 38, 128 }, { 140, 108 }, { 72, 84 }, { 118, 60 }, { 100, 24 } }
for q = 1, #trail - 1 do
  local a, b2 = trail[q], trail[q + 1]
  L(a[1], a[2], b2[1], b2[2], "y"); L(a[1], a[2] + 1, b2[1], b2[2] + 1, "y")
end
V(100, 8, 16, "t"); R(101, 8, 10, 7, "r"); P(110, 8, "."); P(110, 14, ".")   -- the flag at the top
local camps = { { 140, 108 }, { 72, 84 }, { 118, 60 } }
for _, cp in ipairs(camps) do C(cp[1], cp[2], 7, "y") end
outline()
for q, cp in ipairs(camps) do C(cp[1], cp[2], 6, "c"); TC(cp[1] + 1, cp[2] - 3, tostring(q), "k") end
stamp(calSticker(), 2, 98)
local function part(y, n, qs, chs)
  C(192, y + 6, 6, "y"); TC(193, y + 3, tostring(n), "k")
  T(202, y, "Part " .. n, "n"); T(186, y + 14, qs, "k"); T(186, y + 24, chs, "d")
end
part(12, 3, "Questions 23 to 30", "Chapters 12 to 14")
part(54, 2, "Questions 13 to 22", "Chapters 8 to 11")
part(92, 1, "Questions 1 to 12", "Chapters 1 to 7")
T(8, 141, "30 questions. No new math. Find. Plug. Check.", "r")
paper()
save("fig_ch15_map", 4)

return "figures written to " .. OUT
