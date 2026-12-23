# Opens a presentation in PowerPoint, saves a picture of every slide, and measures the real text.
# powershell -ExecutionPolicy Bypass -File check_deck.ps1 -In C:\path\deck.pptx -Out C:\path\pictures
param([string]$In,[string]$Out,[int]$W=1280)
$was = Get-Process POWERPNT -ErrorAction SilentlyContinue
$pp = New-Object -ComObject PowerPoint.Application
try { $p = $pp.Presentations.Open($In, -1, 0, 0); New-Item -ItemType Directory -Force $Out | Out-Null
  $sw=$p.PageSetup.SlideWidth; $sh=$p.PageSetup.SlideHeight; $h=[int]($W*$sh/$sw); $bad=0
  foreach($s in $p.Slides){ $n=$s.SlideIndex; $s.Export((Join-Path $Out ("s{0:d2}.png" -f $n)),'PNG',$W,$h)
    foreach($x in $s.Shapes){
      if($x.HasTable){ if($x.Top+$x.Height -gt 512){ "slide ${n}: table ends at $([math]::Round(($x.Top+$x.Height)/72,2)) in"; $bad++ } }
      if($x.HasTextFrame -and $x.TextFrame.HasText){ $r=$x.TextFrame.TextRange; $m=$x.TextFrame.MarginTop+$x.TextFrame.MarginBottom
        if($r.BoundHeight+$m -gt $x.Height+3){ "slide ${n}: '$($x.Name)' text is $([math]::Round(($r.BoundHeight+$m-$x.Height)/72,2)) in too tall: $($r.Text.Substring(0,[math]::Min(50,$r.Text.Length)))"; $bad++ } }
      if($x.Left -lt -1 -or $x.Top -lt -1 -or $x.Left+$x.Width -gt $sw+1 -or $x.Top+$x.Height -gt $sh+1){ "slide ${n}: '$($x.Name)' is off the slide"; $bad++ } }
    if(-not $s.HasNotesPage -or $s.NotesPage.Shapes.Count -lt 2){ "slide ${n}: no notes"; $bad++ } }
  "$($p.Slides.Count) slides, $bad problems"; $p.Close() } finally { if(-not $was){ $pp.Quit() }; [void][Runtime.InteropServices.Marshal]::ReleaseComObject($pp) }
