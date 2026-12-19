---
status: pending
tags: []
subject: 20th Notebook
topic: Tricks
up: 2
Date: 2026-11-15
Time: 11:10
video link:
---
# Hormone Signaling Pathways — Conceptual Rules

### Lipid-Soluble Hormones (Steroids / Thyroid)
- **Precursor / Structure:** Cholesterol derivatives or tyrosine-derived thyroid rings
- **Mechanism / Receptor:** Crosses membrane directly $\rightarrow$ **Intracellular / Nuclear Receptor**
- **Examples:** Estrogen, Progesterone, Testosterone, Cortisol, Aldosterone, $\text{T}_3/\text{T}_4$, Vitamin D
### Direct Growth Factors & Anabolic Signaling
- **Function:** Direct tissue growth, cell proliferation, and protein synthesis(even proteins for cross membrane permeability)
- **Mechanism / Receptor:** Intrinsic **Receptor Tyrosine Kinase (RTK / MAP Kinase)**
- **Examples:** Insulin, IGF-1, FGF, PDGF, EGF
### Cytokines & Anterior Pituitary Acidophils
- **Function:** Immunomodulation, hematopoiesis, milk formation and acidophil hormone action
- **Mechanism / Receptor:** Non-receptor tyrosine kinase **JAK/STAT pathway** 
- **Examples:** Prolactin^[Prolactin acts on alveolar epithelial cells in the breast to turn on gene transcription for milk proteins (like casein and lactalbumin) and lipid-synthesizing enzymes.], GH, EPO, TPO, Cytokines (IL-2, IL-6, IFN)
### Vasodilation & Diuresis Drivers
- **Function:** Vascular smooth muscle relaxation and sodium/water excretion
- **Mechanism / Receptor:** **cGMP / PKG pathway**
- **Examples:** ANP, BNP, EDRF (Nitric Oxide)
### Smooth Muscle Contraction & Acute Vesicle Release
- **Function:** Immediate smooth muscle constriction or rapid exocytosis
- **Mechanism / Receptor:** **$\text{IP}_3$ / $\text{DAG}$ / $\text{Ca}^{2+}$ ($G_q$ Protein)**
- **Examples:** Oxytocin, Angiotensin II, Vasopressin ($\text{V}_1$), TRH, GnRH^[TRH (on thyrotropes) and GnRH (on gonadotropes) trigger **rapid exocytosis** of pre-stored hormone vesicles (TSH, LH, FSH).], Gastrin
### Trophic Hormones & Metabolic Cascades
- **Function:** Endocrine axis stimulation, gene transcription, and metabolic regulation
- **Mechanism / Receptor:** **cAMP / PKA ($G_s$ Protein)**
- **Examples:** ACTH, TSH, FSH, LH, CRH, GHRH, Glucagon, PTH, Calcitonin, Vasopressin ($\text{V}_2$), CRH^[CRH (on corticotropes) and GHRH (on somatotropes) primarily need to stimulate **gene transcription** specifically turning on pro-opiomelanocortin ($POMC$) to produce ACTH, or $GH1$ to produce Growth Hormone.]
---
```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
        nav += "** &emsp; | &emsp; **";

        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }

        nav += "**";
        dv.paragraph(nav);

    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
