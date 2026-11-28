"""Model-free actual Windows sharing checks in disposable workspace files."""
import ctypes
from ctypes import wintypes
import json
from pathlib import Path
import tempfile
import threading
import time
import unittest
from io_publish import replace_with_retry

api = ctypes.WinDLL('kernel32', use_last_error=True)
api.CreateFileW.argtypes = [wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD,
                           wintypes.LPVOID, wintypes.DWORD, wintypes.DWORD, wintypes.HANDLE]
api.CreateFileW.restype = wintypes.HANDLE
api.CloseHandle.argtypes = [wintypes.HANDLE]
api.CloseHandle.restype = wintypes.BOOL

def reader(path, delete_share=False):
    handle = api.CreateFileW(str(path), 0x80000000, 3 | (4 if delete_share else 0), None, 3, 0x80, None)
    if handle == ctypes.c_void_p(-1).value:
        raise ctypes.WinError(ctypes.get_last_error())
    return handle

class PublicationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parent)
        self.dest = Path(self.temp.name)/'clock.json'
        self.new = Path(self.temp.name)/'clock.json.tmp'
        self.dest.write_text('{"active": 1}')
        self.new.write_text('{"active": 2}')
    def tearDown(self): self.temp.cleanup()
    def test_reader_without_delete_reproduces_failure(self):
        handle = reader(self.dest)
        try:
            with self.assertRaises(PermissionError): replace_with_retry(self.new,self.dest,timeout=0)
            self.assertEqual(json.loads(self.dest.read_text())['active'],1)
            self.assertTrue(self.new.exists())
        finally: api.CloseHandle(handle)
    def test_delete_shared_reader_closure_allows_publication(self):
        handle = reader(self.dest,True)
        # This Windows/filesystem combination still rejected immediate replace
        # with a delete-shared open handle. Do not rely on sharing flags alone.
        release = threading.Timer(.08,lambda: api.CloseHandle(handle)); release.start()
        try: replace_with_retry(self.new,self.dest,timeout=1)
        finally: release.join()
        self.assertEqual(json.loads(self.dest.read_text())['active'],2)
    def test_transient_reader_retry_completes(self):
        handle = reader(self.dest)
        release = threading.Timer(.08,lambda: api.CloseHandle(handle)); release.start()
        try: replace_with_retry(self.new,self.dest,timeout=1)
        finally: release.join()
        self.assertEqual(json.loads(self.dest.read_text())['active'],2)
        self.assertFalse(self.new.exists())
    def test_permanent_conflict_bounded_preserves_both_files(self):
        handle = reader(self.dest); start=time.monotonic()
        try:
            with self.assertRaises(PermissionError): replace_with_retry(self.new,self.dest,timeout=.12)
            self.assertLess(time.monotonic()-start,1)
            self.assertEqual(json.loads(self.dest.read_text())['active'],1)
            self.assertEqual(json.loads(self.new.read_text())['active'],2)
        finally: api.CloseHandle(handle)

if __name__=='__main__': unittest.main(verbosity=2)
