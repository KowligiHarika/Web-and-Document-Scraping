from app import extract_html, extract
def test_html():
    assert extract_html("<p>Hello</p><script>hidden</script>") == "Hello"
def test_text(tmp_path):
    p=tmp_path/"sample.txt"
    p.write_text("Hello",encoding="utf-8")
    assert extract(str(p)) == "Hello"
