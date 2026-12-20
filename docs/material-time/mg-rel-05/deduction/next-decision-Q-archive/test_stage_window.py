import os
from pathlib import Path
import subprocess
import pytest
from stage_window import digest, git, stage_exact


def make_repository(path):
    subprocess.run(["git","init","-q",str(path)],check=True)
    (path/"base.txt").write_text("old\n")
    git(path,"add","base.txt")
    git(path,"-c","user.name=Control","-c","user.email=control@example.org",
        "commit","-qm","initial")
    (path/"base.txt").write_text("new\n")
    (path/"new data.bin").write_bytes(b"\x00\x01\xff\n")
    (path/"untouched.txt").write_text("exclude me\n")
    return path/".git/index"


def expected(path):
    return {name: ((path/name).stat().st_size,digest(path/name))
            for name in ("base.txt","new data.bin")}


def test_exact_stage_and_parity(tmp_path):
    index=make_repository(tmp_path)
    names=expected(tmp_path)
    result=stage_exact(tmp_path,names,index)
    actual=git(tmp_path,"ls-files","--stage","-z")
    assert result["changed"]==2
    assert b"untouched.txt" not in actual
    assert git(tmp_path,"show",":new data.bin")==b"\x00\x01\xff\n"
    git(tmp_path,"reset","-q","HEAD")
    git(tmp_path,"add","--","base.txt","new data.bin")
    assert git(tmp_path,"ls-files","--stage","-z")==actual


def test_reject_changed_bytes_before_real_index(tmp_path):
    index=make_repository(tmp_path)
    names=expected(tmp_path)
    (tmp_path/"base.txt").write_text("changed after capture\n")
    with pytest.raises(ValueError,match="staged bytes differ"):
        stage_exact(tmp_path,names,index)
    assert not git(tmp_path,"diff","--cached","--name-only")


def test_preserve_other_staged_changes(tmp_path):
    index=make_repository(tmp_path)
    git(tmp_path,"add","untouched.txt")
    before=git(tmp_path,"ls-files","--stage","-z")
    with pytest.raises(ValueError,match="already contains"):
        stage_exact(tmp_path,expected(tmp_path),index)
    assert git(tmp_path,"ls-files","--stage","-z")==before
