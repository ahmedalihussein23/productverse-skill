from pathlib import Path
import re,subprocess,unittest
ROOT=Path(__file__).resolve().parents[1]

class ProductVerseDemoTests(unittest.TestCase):
 def test_three_demo_models_and_accessible_controls(self):
  page=(ROOT/"demo/index.html").read_text()
  for name in ["box","bottle","watch"]:self.assertIn(f'value="{name}"',page)
  self.assertIn('aria-label="Rotate left"',page);self.assertIn('aria-label="Rotatable procedural product model"',page)
  self.assertIn("prefers-reduced-motion:reduce",page.replace(" ",""));self.assertIn("getContext('webgl'",page)
 def test_demo_uses_no_remote_libraries_or_assets(self):
  page=(ROOT/"demo/index.html").read_text()
  self.assertNotRegex(page,r"https?://|<script[^>]+src=")
 def test_javascript_syntax(self):
  page=(ROOT/"demo/index.html").read_text(); scripts=re.findall(r"<script>(.*?)</script>",page,re.S)
  self.assertEqual(len(scripts),1)
  with open(ROOT/"demo/_syntax_check.js","w") as f:f.write(scripts[0])
  try:r=subprocess.run(["node","--check",str(ROOT/"demo/_syntax_check.js")],capture_output=True,text=True);self.assertEqual(r.returncode,0,r.stderr)
  finally:(ROOT/"demo/_syntax_check.js").unlink(missing_ok=True)

if __name__=="__main__":unittest.main()
