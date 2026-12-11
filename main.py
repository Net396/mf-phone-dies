"""Entry for make.fun bounty: Phone Dies at 1%: One-Line Joke Contest."""
import os
TEXT="At 1% my phone turns Victorian: I dim the screen, whisper 'stay with me,' and type goodbye like it's a telegram."
def main():
    assert 1<=len(TEXT)<=140
    out=os.environ.get("OUTPUT_DIR","/output")
    os.makedirs(out,exist_ok=True)
    open(os.path.join(out,"entry.txt"),"w",encoding="utf-8").write(TEXT)
if __name__=="__main__": main()
