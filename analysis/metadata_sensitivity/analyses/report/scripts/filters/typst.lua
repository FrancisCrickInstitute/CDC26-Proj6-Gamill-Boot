-- Pandoc Lua filter for the Typst (PDF) version of the report.
-- * figures: use the vector SVG beside each PNG, at full text width
-- * ::: landscape  -> a landscape page (wide tables and figures fitted, not cut off)
-- * ::: tablenote, smalltable, pending, callout, caveat -> styled blocks
-- * empty anchor spans ([]{#id}) are dropped: Typst labels need something to attach to

local function file_exists(p)
  local f = io.open(p, "r")
  if f then f:close() return true end
  return false
end

local function file_size(p)
  local f = io.open(p, "rb")
  if not f then return nil end
  local n = f:seek("end")
  f:close()
  return n
end

-- Vector SVG in the PDF, except for figures whose SVG is large (dense scatter plots, hatched grids): those use the
-- PNG, so that the PDF stays small enough to share (and under the 5 MB limit of the GitHub push).
local SVG_MAX = 600000

function Image(img)
  local src = img.src
  local svg = src:gsub("%.png$", ".svg")
  if svg ~= src and file_exists(svg) and (file_size(svg) or 0) <= SVG_MAX then src = svg end
  img.src = "../" .. src
  img.attributes["width"] = img.attributes["width"] or "100%"
  return img
end

function Span(s)
  if s.identifier ~= "" and #s.content == 0 then
    return {}
  end
end

local function wrap(open, blocks, close)
  local out = { pandoc.RawBlock("typst", open) }
  for _, b in ipairs(blocks) do table.insert(out, b) end
  table.insert(out, pandoc.RawBlock("typst", close))
  return out
end

function Div(d)
  local c = d.classes
  local blocks = d.content
  if c:includes("smalltable") then
    blocks = wrap("#[\n#show table: set text(6.2pt)", blocks, "]")
  end
  if c:includes("landscape") then
    return wrap("#page(flipped: true)[", blocks, "]")
  end
  if c:includes("tablenote") then
    return wrap("#block(above: 0.3em, below: 1.3em)[\n#set text(7pt, fill: luma(80))", blocks, "]")
  end
  if c:includes("pending") then
    return wrap("#block(fill: luma(246), stroke: (paint: luma(150), dash: \"dashed\", thickness: 0.6pt), inset: 8pt, radius: 2pt, width: 100%)[", blocks, "]")
  end
  if c:includes("callout") then
    return wrap("#block(fill: rgb(\"#f3f7fb\"), stroke: (left: 2.5pt + rgb(\"#004488\")), inset: 8pt, width: 100%)[", blocks, "]")
  end
  if c:includes("caveat") then
    return wrap("#block(fill: rgb(\"#fbf4f5\"), stroke: (left: 2.5pt + rgb(\"#BB5566\")), inset: 8pt, width: 100%)[", blocks, "]")
  end
  if c:includes("smalltable") then
    return blocks
  end
end
