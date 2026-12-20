import importlib.util, os, subprocess, sys, tempfile, unittest
from pathlib import Path
SRC = Path(__file__).parent.parent / "tools"
spec = importlib.util.spec_from_loader("tools_mod", loader=None)
mod = importlib.util.module_from_spec(spec)
exec(compile(SRC.read_text(), str(SRC), "exec"), mod.__dict__)

class T(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.root = Path(self.tmp.name)
    def tearDown(self): self.tmp.cleanup()
    def test_seven_tools_no_muse(self):
        self.assertEqual(len(mod.TOOLS), 7)
        self.assertNotIn('muse', [t[0] for t in mod.TOOLS])
    def test_missing_repo(self):
        e = [x for x in mod.entries(self.root, {}) if x["name"]=="ai"][0]
        self.assertEqual(e["status"], "missing-repo")
    def test_detect_entry(self):
        d = self.root/"facebook-downloader"; d.mkdir(); (d/"fb_menu.py").write_text("")
        e = [x for x in mod.entries(self.root, {}) if x["name"]=="facebook"][0]
        self.assertEqual((e["status"], e["argv"]), ("ok", ["python3","fb_menu.py"]))
    def test_detect_video_and_capcut(self):
        d = self.root/"process-video"; d.mkdir(); (d/"video_tool.py").write_text("")
        e = [x for x in mod.entries(self.root, {}) if x["name"]=="video"][0]
        self.assertEqual((e["status"], e["argv"]), ("ok", ["python3","video_tool.py"]))
        d = self.root/"capcut-exporter"; d.mkdir(); (d/"capcut-export").write_text("")
        e = [x for x in mod.entries(self.root, {}) if x["name"]=="capcut"][0]
        self.assertEqual((e["status"], e["argv"]), ("ok", ["python3","capcut-export"]))
    def test_jd2_missing_runtime(self):
        import unittest.mock as mock
        d = self.root/"jd2-1fichier-pkg-fix"/"scripts"; d.mkdir(parents=True); (d/"JD2Fix-Menu.ps1").write_text("")
        with mock.patch.object(mod.shutil, "which", return_value=None):
            e = [x for x in mod.entries(self.root, {}) if x["name"]=="jd2"][0]
        self.assertEqual(e["status"], "missing-runtime")
    def test_config_override(self):
        e = [x for x in mod.entries(self.root, {"commands":{"jd2":["menu.cmd"]}}) if x["name"]=="jd2"][0]
        self.assertEqual(e["argv"], ["menu.cmd"])
    def test_list_and_plain_no_ansi(self):
        env = {**os.environ, "TOOLS_ROOT": str(self.root), "NO_COLOR": "1"}
        out = subprocess.run([sys.executable, str(SRC), "--list"], capture_output=True, text=True, env=env)
        self.assertEqual(out.returncode, 0); self.assertNotIn("\033[", out.stdout)
        self.assertNotIn("Muse", out.stdout)
        out = subprocess.run([sys.executable, str(SRC), "--plain"], input="q\n", capture_output=True, text=True, env=env)
        self.assertEqual(out.returncode, 0)
    def test_non_tty_no_prompt(self):
        env = {**os.environ, "TOOLS_ROOT": str(self.root)}
        out = subprocess.run([sys.executable, str(SRC)], capture_output=True, text=True, env=env)
        self.assertEqual(out.returncode, 2); self.assertIn("--list", out.stderr)
    def test_dry_run_unknown(self):
        out = subprocess.run([sys.executable, str(SRC), "nope"], capture_output=True, text=True)
        self.assertEqual(out.returncode, 2)
if __name__ == "__main__": unittest.main()
