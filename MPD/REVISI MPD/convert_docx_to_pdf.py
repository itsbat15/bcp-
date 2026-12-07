import os
import subprocess
import sys

def convert_to_pdf(docx_path, pdf_path):
    docx_path = os.path.abspath(docx_path)
    pdf_path = os.path.abspath(pdf_path)
    
    ps_script = f'''
$word = New-Object -ComObject Word.Application
$word.Visible = $false
try {{
    $doc = $word.Documents.Open("{docx_path}")
    $doc.SaveAs([ref] "{pdf_path}", [ref] 17) # 17 = wdFormatPDF
    $doc.Close()
    Write-Host "PDF_CONVERSION_SUCCESS"
}} catch {{
    Write-Host "PDF_CONVERSION_ERROR: $($_.Exception.Message)"
}} finally {{
    $word.Quit()
}}
'''
    temp_ps = os.path.abspath("temp_convert.ps1")
    with open(temp_ps, "w", encoding="utf-8") as f:
        f.write(ps_script)
        
    res = subprocess.run(["powershell", "-ExecutionPolicy", "Bypass", "-File", temp_ps], capture_output=True, text=True)
    print("PowerShell Output:", res.stdout.strip())
    if os.path.exists(temp_ps):
        os.remove(temp_ps)
        
    if os.path.exists(pdf_path) and os.path.getsize(pdf_path) > 0:
        print(f"SUCCESS: {pdf_path} ({os.path.getsize(pdf_path)} bytes)")
        return True
    else:
        print(f"FAILED to convert {docx_path}")
        return False

if __name__ == "__main__":
    docx_f = sys.argv[1] if len(sys.argv) > 1 else r"c:\Users\ARIEL\OneDrive - MSFT\Documents\SEMESTER 7\MPD & BCP\MPD\REVISI MPD\Materi_Diskusi_DRP_dan_Serangan_Siber_ITK.docx"
    pdf_f = sys.argv[2] if len(sys.argv) > 2 else r"c:\Users\ARIEL\OneDrive - MSFT\Documents\SEMESTER 7\MPD & BCP\MPD\REVISI MPD\Materi_Diskusi_DRP_dan_Serangan_Siber_ITK.pdf"
    convert_to_pdf(docx_f, pdf_f)
