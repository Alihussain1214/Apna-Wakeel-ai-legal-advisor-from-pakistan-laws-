import re
import PyPDF2

def split_by_sections(text, pattern):
    chunks = re.split(pattern, text, flags=re.MULTILINE)
    sections = []
    matches = list(re.finditer(pattern, text, flags=re.MULTILINE))
    last_end = 0
    for match in matches:
        start, end = match.span()
        sections.append(text[last_end:start].strip())
        last_end = end
    sections.append(text[last_end:].strip())
    sections = [section for section in sections if section]
    return sections

def load_pdf(file_path):
    pdf_text = ""
    with open(file_path, 'rb') as file:
        reader = PyPDF2.PdfReader(file)
        num_pages = len(reader.pages)
        for page_num in range(num_pages):
            page = reader.pages[page_num]
            pdf_text += page.extract_text() + "\n"
    return pdf_text

# Pakistan's Constitution
constitution_text = load_pdf("Pakistan's Constitution.pdf")
constitution_pattern = r'(?m)(?=^\[?\d+[A-Z]?\.\s+)'
constitution_sections = split_by_sections(constitution_text, constitution_pattern)
print("1. Pakistan's Constitution.pdf splitted.✔️")

# Pakistan Penal Code
ppc_text = load_pdf("Pakistan Penal Code.pdf")
ppc_pattern = r'(?m)(?=^\d+(-[A-Za-z])?\.\s+)'
ppc_sections = split_by_sections(ppc_text, ppc_pattern)
print("2. Pakistan Penal Code.pdf splitted.✔️")

# Code of Criminal Procedure 1898
crpc_text = load_pdf("Code of criminal procedure 1898.pdf")
crpc_pattern = r'(?m)(?=^\d+(-[A-Za-z])?\.\s+)'
crpc_sections = split_by_sections(crpc_text, crpc_pattern)
print("3. Code of criminal procedure 1898.pdf splitted.✔️")

# THE CODE OF CIVIL PROCEDURE, 1908
cpc_text = load_pdf("THE CODE OF CIVIL PROCEDURE, 1908.pdf")
cpc_pattern = r'(?m)(?=^\d+\.\s+)'
cpc_sections = split_by_sections(cpc_text, cpc_pattern)
print("4. THE CODE OF CIVIL PROCEDURE, 1908.pdf splitted.✔️")

# QANUN-E-SHAHADAT ORDER, 1984
qso_text = load_pdf("QANUN-E-SHAHADAT ORDER, 1984.pdf")
qso_pattern = r'(?m)(?=^\d+\.\s+)'
qso_sections = split_by_sections(qso_text, qso_pattern)
print("5. QANUN-E-SHAHADAT ORDER, 1984.pdf splitted.✔️")

# Muslim-Family-Laws-Ordinance-1961
mflo_text = load_pdf("Muslim-Family-Laws-Ordinance-1961.pdf")
mflo_pattern = r'(?m)(?=^\d+\.\s+)'
mflo_sections = split_by_sections(mflo_text, mflo_pattern)
print("6. Muslim-Family-Laws-Ordinance-1961.pdf.✔️")

# THE SPECIFIC RELIEF ACT, 1877
sra_text = load_pdf("THE SPECIFIC RELIIEF ACT, 1877.pdf")
sra_pattern = r'(?m)(?=^\d+\.\s+)'
sra_sections = split_by_sections(sra_text, sra_pattern)
print("7. THE SPECIFIC RELIEF ACT, 1877.pdf.✔️")
print("Done")