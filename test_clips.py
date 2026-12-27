import subprocess as sp
import tempfile
from pathlib import Path
import unittest
from clips import MODES, job, export


class Clips(unittest.TestCase):
    def test_invalid(self):
        for start, seconds in [(-1, 1), (0, 0), (float('nan'), 1)]:
            with self.assertRaises(ValueError):
                job("x", "GIF", start, seconds, "y")

    def test_formats(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp)/'sample video.mp4'
            sp.run(['ffmpeg','-v','error','-f','lavfi','-i','testsrc2=size=320x180:rate=15',
                    '-f','lavfi','-i','sine','-t','2',str(src)],check=True)
            for index, suffix in enumerate(('mp4','mp4','gif','m4a','png')):
                dest = Path(tmp)/f'clip{index}.{suffix}'
                export(src,MODES[index],.1,1,dest)
                types = sp.check_output(['ffprobe','-v','error','-show_entries','stream=codec_type',
                                         '-of','csv=p=0',str(dest)],text=True).split()
                self.assertEqual(set(types),({'video','audio'},{'video'},{'video'},{'audio'},{'video'})[index])
            original = src.read_bytes()
            with self.assertRaises(ValueError):
                export(src,MODES[0],0,1,src)
            self.assertEqual(original,src.read_bytes())
