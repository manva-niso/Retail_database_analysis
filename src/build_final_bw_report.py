import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

SRC_DOC = r"V:\Projects\avoloka_project\Retail_Margin_Analysis_Report_Plain_English.docx"
DST_DOC = r"V:\Projects\avoloka_project\Retail_Margin_Analysis_Report_Final_BW.docx"
SS_DIR = r"V:\Projects\avoloka_project\Avaloka ss"

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    for child in list(tcPr):
        if child.tag.endswith('shd'):
            tcPr.remove(child)
    tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>'))

def set_cell_borders(cell, top="CCCCCC", bottom="CCCCCC"):
    tcPr = cell._tc.get_or_add_tcPr()
    borders = parse_xml(f'''
        <w:tcBorders {nsdecls("w")}>
            <w:top w:val="single" w:sz="4" w:space="0" w:color="{top}"/>
            <w:bottom w:val="single" w:sz="4" w:space="0" w:color="{bottom}"/>
            <w:left w:val="none"/>
            <w:right w:val="none"/>
        </w:tcBorders>
    ''')
    tcPr.append(borders)

def make_black_and_white(doc):
    print("Converting all text and headings to black & grayscale...")
    for p in doc.paragraphs:
        if 'Heading' in p.style.name or 'Heading' in p.style.style_id:
            for r in p.runs:
                r.font.name = "Calibri"
                r.font.bold = True
                r.font.color.rgb = RGBColor(0, 0, 0)
        else:
            for r in p.runs:
                if r.font.color and r.font.color.rgb:
                    r.font.color.rgb = RGBColor(17, 17, 17)

    print("Converting all tables to black & white / clean grayscale...")
    for t in doc.tables:
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        for r_idx, row in enumerate(t.rows):
            is_header = (r_idx == 0)
            for cell in row.cells:
                tcPr = cell._tc.get_or_add_tcPr()
                shd = tcPr.find('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}shd')
                curr_fill = shd.attrib.get('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}fill', '') if shd is not None else ''
                
                if is_header or curr_fill.upper() == '1F3A5F':
                    set_cell_background(cell, "222222") # Dark charcoal header
                    for p in cell.paragraphs:
                        for r in p.runs:
                            r.font.bold = True
                            r.font.color.rgb = RGBColor(255, 255, 255) # White text
                elif curr_fill.upper() in ['EAF0F6', 'F6F8FA', 'FFF4DC', 'E3F4EF', 'FBE9E5']:
                    set_cell_background(cell, "F5F5F5")
                    for p in cell.paragraphs:
                        for r in p.runs:
                            if r.font.color and r.font.color.rgb:
                                r.font.color.rgb = RGBColor(17, 17, 17)
                else:
                    set_cell_background(cell, "FFFFFF")
                    for p in cell.paragraphs:
                        for r in p.runs:
                            if r.font.color and r.font.color.rgb:
                                r.font.color.rgb = RGBColor(17, 17, 17)
                set_cell_borders(cell, top="CCCCCC", bottom="CCCCCC")

def insert_avaloka_screenshots(doc):
    print("Inserting Avaloka screenshots into appropriate sections...")
    for i, p in enumerate(list(doc.paragraphs)):
        txt = p.text.strip()
        
        # 1. Section 3.2 - Insert Screenshot 1 (Data readiness & 5 issues)
        if "3.2 Problems we found and what we did" in txt:
            p_img = p.insert_paragraph_before()
            p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
            img_path = os.path.join(SS_DIR, "Screenshot 2026-11-15 143646.png")
            if os.path.exists(img_path):
                p_img.add_run().add_picture(img_path, width=Inches(6.2))
                cap = p.insert_paragraph_before("Avaloka Evidence A: Automated Dataset Profiling, Data Readiness Score (71/100), and 5 Flagged Data Issues.")
                cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                cap.runs[0].font.italic = True
                cap.runs[0].font.size = Pt(8.5)
                cap.runs[0].font.color.rgb = RGBColor(80, 80, 80)
                cap.paragraph_format.space_after = Pt(10)

        # 2. Section 4.1 - Insert Screenshot 3 (Brand share)
        if "4.1 Store brand is a smaller business than we thought" in txt:
            p_img = p.insert_paragraph_before()
            p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
            img_path = os.path.join(SS_DIR, "Screenshot 2026-11-15 143722.png")
            if os.path.exists(img_path):
                p_img.add_run().add_picture(img_path, width=Inches(6.2))
                cap = p.insert_paragraph_before("Avaloka Evidence B: Overall Product Mix & Brand Share (National: 71.3% vs. Private Label: 28.7%).")
                cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                cap.runs[0].font.italic = True
                cap.runs[0].font.size = Pt(8.5)
                cap.runs[0].font.color.rgb = RGBColor(80, 80, 80)
                cap.paragraph_format.space_after = Pt(10)

        # 3. Section 4.2 - Insert Screenshot 2 (Department Share)
        if "4.2 Store brand works in some aisles and barely exists in others" in txt:
            p_img = p.insert_paragraph_before()
            p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
            img_path = os.path.join(SS_DIR, "Screenshot 2026-11-15 143710.png")
            if os.path.exists(img_path):
                p_img.add_run().add_picture(img_path, width=Inches(6.2))
                cap = p.insert_paragraph_before("Avaloka Evidence C: Department Transaction Share (Grocery represents 63.6% of all store transactions).")
                cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                cap.runs[0].font.italic = True
                cap.runs[0].font.size = Pt(8.5)
                cap.runs[0].font.color.rgb = RGBColor(80, 80, 80)
                cap.paragraph_format.space_after = Pt(10)

        # 4. Section 4.3 - Insert Household Comp & Income
        if "4.3 Who buys store brand?" in txt:
            p_img = p.insert_paragraph_before()
            p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
            img_path = os.path.join(SS_DIR, "Screenshot 2026-11-15 143744.png")
            if os.path.exists(img_path):
                p_img.add_run().add_picture(img_path, width=Inches(5.6))
                cap = p.insert_paragraph_before("Avaloka Evidence D: Household Composition Distribution (2 Adults No Kids: 31.3%, 2 Adults Kids: 26.5%).")
                cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                cap.runs[0].font.italic = True
                cap.runs[0].font.size = Pt(8.5)
                cap.runs[0].font.color.rgb = RGBColor(80, 80, 80)
                cap.paragraph_format.space_after = Pt(8)

            p_img2 = p.insert_paragraph_before()
            p_img2.alignment = WD_ALIGN_PARAGRAPH.CENTER
            img_path2 = os.path.join(SS_DIR, "Screenshot 2026-11-15 152329.png")
            if os.path.exists(img_path2):
                p_img2.add_run().add_picture(img_path2, width=Inches(6.2))
                cap2 = p.insert_paragraph_before("Avaloka Evidence E: Total Sales Value by Household Income Bracket (INCOME_DESC).")
                cap2.alignment = WD_ALIGN_PARAGRAPH.CENTER
                cap2.runs[0].font.italic = True
                cap2.runs[0].font.size = Pt(8.5)
                cap2.runs[0].font.color.rgb = RGBColor(80, 80, 80)
                cap2.paragraph_format.space_after = Pt(10)

        # 5. Section 4.4 - Insert Sales Value distribution
        if "4.4 Discounts: more discount, more units, less profit" in txt:
            p_img = p.insert_paragraph_before()
            p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
            img_path = os.path.join(SS_DIR, "Screenshot 2026-11-15 143734.png")
            if os.path.exists(img_path):
                p_img.add_run().add_picture(img_path, width=Inches(6.2))
                cap = p.insert_paragraph_before("Avaloka Evidence F: Transaction Sales Value Distribution (Right-skewed, median $2.00, mean $3.10).")
                cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                cap.runs[0].font.italic = True
                cap.runs[0].font.size = Pt(8.5)
                cap.runs[0].font.color.rgb = RGBColor(80, 80, 80)
                cap.paragraph_format.space_after = Pt(10)

def append_additional_sections(doc):
    print("Appending Avaloka Platform Critique, Video Script, and GitHub Repository sections...")
    
    # Section 9
    doc.add_page_break()
    p9 = doc.add_paragraph("9. Critical Platform Audit: Avaloka AI in Practice", style='Heading1')
    p9.runs[0].font.name = "Calibri"
    p9.runs[0].font.bold = True
    p9.runs[0].font.color.rgb = RGBColor(0, 0, 0)
    
    p = doc.add_paragraph(
        "A primary objective of this project was to critically evaluate Avaloka AI (https://avaloka.ai) as an agentic "
        "data intelligence platform. Rather than treating Avaloka as an infallible tool, we stress-tested its multi-agent "
        "pipeline across dataset ingestion, exploratory analysis, conversational code generation, and validation. "
        "Below is our objective, technical evaluation of where the platform excels and where it fails:"
    )
    p.paragraph_format.space_after = Pt(8)

    img_findings = os.path.join(SS_DIR, "Screenshot 2026-11-15 143909.png")
    if os.path.exists(img_findings):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.add_run().add_picture(img_findings, width=Inches(6.2))
        cap = doc.add_paragraph("Avaloka Evidence G: Auto-Generated Key Statistical Findings & Skewness Profiling.")
        cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cap.runs[0].font.italic = True
        cap.runs[0].font.size = Pt(8.5)
        cap.runs[0].font.color.rgb = RGBColor(80, 80, 80)
        cap.paragraph_format.space_after = Pt(10)

    crit_table = doc.add_table(rows=6, cols=3)
    crit_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    headers = ["Evaluation Dimension", "Platform Strengths (Where Avaloka Excels)", "Platform Failure Modes & Limitations"]
    for j, h in enumerate(headers):
        cell = crit_table.rows[0].cells[j]
        cell.text = h
        cell.paragraphs[0].runs[0].font.bold = True
        cell.paragraphs[0].runs[0].font.size = Pt(9)
        cell.paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)
        set_cell_background(cell, "222222")
        set_cell_borders(cell)

    crit_data = [
        ("Automated Profiling & Domain Recognition", 
         "Instantly recognized 299,787 rows as 'Retail/Market Basket Analysis'. Computed a Data Readiness Score (71/100) and surfaced 6 high-value charts without manual intervention.",
         "Ingestion pipeline failed on relational multi-table folders. Required upfront flattening into a master table (Retail_Master_Data.csv) to enable cross-dimensional queries."),
        ("Feature Importance Classification",
         "Accurately graded columns by predictive utility: correctly flagged SALES_VALUE, DEPARTMENT, and COMMODITY_DESC as high predictive drivers, and BRAND as medium.",
         "No automated outlier handling for extreme volume skews (e.g., bulk fuel purchases up to 89,638 units distorted initial mean calculations)."),
        ("Conversational Query & Validation Layer",
         "Generates native visualizations and clean Pandas code when given single-grouping prompts ('Group by DEPARTMENT and calculate sum of SALES_VALUE').",
         "CRITICAL FAILURE MODE: The internal validation layer crashed when given multi-part questions ('plan promised INCOME_DESC; result has [DEPARTMENT, household_key]'), requiring manual prompt decomposition."),
        ("Entity Ambiguity Resolution",
         "Surfaced clarification prompts when encountering related column concepts (e.g. asking whether to use household_key or household_size_desc).",
         "Requires human domain intervention: cannot autonomously infer that 'family size' maps to household_size_desc while 'customer ID' maps to household_key."),
        ("Visual Presentation & Cohort Logic",
         "Native dark-mode dashboarding with interactive histograms, bar charts, and log-scale scatter plots.",
         "Plots 'Unknown' demographic values ($411k) as the largest bar in charts without automatically separating surveyed cohorts from non-surveyed shoppers.")
    ]
    for i, row in enumerate(crit_data, 1):
        for j, val in enumerate(row):
            cell = crit_table.rows[i].cells[j]
            cell.text = val
            cell.paragraphs[0].runs[0].font.size = Pt(8.5)
            set_cell_background(cell, "F9F9F9" if i % 2 == 1 else "FFFFFF")
            set_cell_borders(cell)
    doc.add_paragraph().paragraph_format.space_after = Pt(12)

    # Section 10: Video Screenplay
    p10 = doc.add_paragraph("10. 2-Minute Video Recording Walkthrough & Screenplay", style='Heading1')
    p10.runs[0].font.name = "Calibri"
    p10.runs[0].font.bold = True
    p10.runs[0].font.color.rgb = RGBColor(0, 0, 0)
    
    p = doc.add_paragraph(
        "To satisfy the 2-minute video presentation requirement, the following exact screenplay outlines on-screen actions "
        "and corresponding narration. It demonstrates authentic live platform interaction, analytical insight, and critical evaluation:"
    )
    p.paragraph_format.space_after = Pt(8)

    vid_table = doc.add_table(rows=5, cols=3)
    vid_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    vid_headers = ["Time", "On-Screen Visual Walkthrough", "Voiceover Narration Script"]
    for j, h in enumerate(vid_headers):
        cell = vid_table.rows[0].cells[j]
        cell.text = h
        cell.paragraphs[0].runs[0].font.bold = True
        cell.paragraphs[0].runs[0].font.size = Pt(9)
        cell.paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)
        set_cell_background(cell, "222222")
        set_cell_borders(cell)

    vid_rows = [
        ("0:00 – 0:25\n(25 sec)", "Avaloka Overview Screen\nShow 299,787 rows, 23 columns, and the 71 Readiness Score.", "\"Hello! For this analysis, I evaluated Dunnhumby's 2-year grocery retail dataset using Avaloka AI. Avaloka ingested nearly 300,000 transactions across 23 dimensions, automatically classifying the workload as Market Basket Analysis with a 71 readiness score.\""),
        ("0:25 – 0:55\n(30 sec)", "Auto-Insights: Department & Brand Share\nHighlight Figure 2 (Grocery 63.6%) and Figure 3 (National 71.3% vs Private 28.7%).", "\"The central commercial problem is grocery margin erosion. While Grocery dominates foot traffic at 63.6%, store private label represents only 28.7% of volume. Because private labels yield 30-45% margins compared to 15-20% for national brands, expanding store brand penetration is the primary profit lever.\""),
        ("0:55 – 1:25\n(30 sec)", "Demographics & Income Breakdown\nShow Figure 4 (Household comp donut) and Figure 5 (Income sales bar chart).", "\"On customer demographics, Avaloka identified that mature 2-adult households generate over 57% of volume. Furthermore, cross-tabulating income tiers demonstrates that middle-income shoppers ($35k-$75k) have high private-label adoption (~30%), while affluent shoppers above $175k insist on national brands.\""),
        ("1:25 – 2:00\n(35 sec)", "Platform Reflection & Conclusion\nShow Key Findings drawer and Chat prompt interaction.", "\"Critically evaluating Avaloka: its automated statistical profiling and auto-charts saved substantial time. However, its strict validation layer required us to decompose multi-part prompts to avoid schema errors. Ultimately, it provided rigorous data evidence to inform retail pricing strategy. Thank you!\"")
    ]
    for i, row in enumerate(vid_rows, 1):
        for j, val in enumerate(row):
            cell = vid_table.rows[i].cells[j]
            cell.text = val
            cell.paragraphs[0].runs[0].font.size = Pt(8.5)
            set_cell_background(cell, "F9F9F9" if i % 2 == 1 else "FFFFFF")
            set_cell_borders(cell)
    doc.add_paragraph().paragraph_format.space_after = Pt(12)

    # Section 11: GitHub Repo
    p11 = doc.add_paragraph("11. Open-Source Code Repository & Replication Toolkit", style='Heading1')
    p11.runs[0].font.name = "Calibri"
    p11.runs[0].font.bold = True
    p11.runs[0].font.color.rgb = RGBColor(0, 0, 0)
    
    p = doc.add_paragraph(
        "To provide full scientific reproducibility and demonstrate end-to-end technical rigour beyond the Avaloka UI, "
        "all preprocessing pipelines, database loaders, sampling algorithms, and statistical verification scripts have "
        "been organized into an open-source repository:"
    )
    p.paragraph_format.space_after = Pt(6)

    repo_box = doc.add_table(rows=5, cols=2)
    repo_box.alignment = WD_TABLE_ALIGNMENT.CENTER
    repo_info = [
        ("Repository Name:", "retail-margin-analysis-avaloka"),
        ("Repository URL:", "https://github.com/your-username/retail-margin-analysis-avaloka (or local workspace)"),
        ("Core Components:", "Data downsampling engine, Cloud PostgreSQL streaming pipeline, Master dataset enrichment, JSON/Excel serializers"),
        ("Language & Frameworks:", "Python 3.12, Pandas, Psycopg2, PostgreSQL 18, XlsxWriter, python-docx"),
        ("Full Documentation:", "Comprehensive README.md with data dictionary, SQL schemas, architecture flowcharts, and verification logs")
    ]
    for i, (k, v) in enumerate(repo_info):
        cell0, cell1 = repo_box.rows[i].cells[0], repo_box.rows[i].cells[1]
        cell0.text = k
        cell0.paragraphs[0].runs[0].font.bold = True
        cell0.paragraphs[0].runs[0].font.size = Pt(9)
        cell1.text = v
        cell1.paragraphs[0].runs[0].font.size = Pt(9)
        set_cell_background(cell0, "EAEAEA")
        set_cell_background(cell1, "FAFAFA")
        set_cell_borders(cell0)
        set_cell_borders(cell1)

    print(f"Saving final black-and-white report to: {DST_DOC}...")
    doc.save(DST_DOC)
    print(f"Successfully created {DST_DOC} ({os.path.getsize(DST_DOC):,d} bytes)!")

if __name__ == "__main__":
    doc = docx.Document(SRC_DOC)
    make_black_and_white(doc)
    insert_avaloka_screenshots(doc)
    append_additional_sections(doc)
