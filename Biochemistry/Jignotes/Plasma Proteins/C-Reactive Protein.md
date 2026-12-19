---
status: pending
tags: []
subject: Biochemistry
topic: Plasma Proteins
up: 612
---

# C-Reactive Protein

### C-Reactive Protein (CRP)

C-Reactive Protein (CRP) is a major, highly sensitive acute phase protein found in the blood. It is a reliable biological marker used clinically to assess tissue injury, [[Hospital Infection Control|infection]], and [[inflammation]].

#### Origin of the Name
The name is derived from its unique ability to react with the C-polysaccharide found in the capsule of Streptococcus Pneumoniae (Streptococcus pneumoniae). 

#### Biochemical Characteristics and Synthesis
*   **Structure:** It is a beta-globulin with a molecular weight of approximately 115 to 140 kD.
*   **Site of Synthesis:** Predominantly synthesized by [[Bilirubin Metabolism|hepatocytes]] in the liver, with some production also occurring in adipocytes.
*   **Primary Stimulus:** The synthesis of CRP is primarily stimulated by the cytokine [[Cytokines\|interleukin-6]] ([[Cytokines|IL-6]]), which is released from [[macrophages]] and mononuclear phagocytic cells during inflammatory states. Interleukin-1 (IL-1) also participates in stimulating its synthesis.

> [!warning] Diagram Alert
> flowchart showing the synthesis of CRP in the liver induced by IL-6 and its downstream effects on complement activation and macrophage phagocytosis

#### Biological Functions
CRP plays a direct role in the body's [[Natural Killer Cells|innate immune system]] and local tissue responses:
*   **Complement Activation:** It binds selectively to specific structures on invading pathogens and activates the [[complement system]] to facilitate pathogen destruction.
*   **Opsonization:** CRP enhances [[Phagocytosis|phagocytosis]] by acting as an opsonin for macrophages.
*   **Endothelial Modulation:** It induces the expression of various cell adhesion molecules (such as [[C-reactive protein in Cardiovascular disease|ICAM]], VCAM, and selectins). 
*   **Vascular Tone:** CRP attenuates [[nitric oxide]] (NO) production by downregulating the expression of nitric oxide synthase (NOS). 

> **Mnemonic for CRP Functions:**
> **C** - **C**omplement activation 
> **R** - **R**ecognizes pneumococci (C-polysaccharide)
> **P** - **P**hagocytosis enhancement (opsonization)

#### Clinical Significance
Measurements of CRP are used extensively in clinical settings to monitor inflammatory responses and cardiovascular risk.

**1. General Inflammatory Marker (Standard CRP)**
*   In healthy individuals, the normal concentration of CRP is very low, typically < 1 mg/dL.
*   During an acute phase response (e.g., bacterial infection, trauma, surgery, or malignancy), CRP levels can increase dramatically, rising up to 50 to 1000-fold.
*   **Kinetics:** CRP is an early marker. When an inflammation or infection subsides, CRP levels fall rapidly, returning to normal much quicker than the ESR (ESR). Therefore, standard CRP is excellent for the continuous follow-up of patients with inflammatory diseases.

**2. Cardiovascular Risk Predictor (High-Sensitivity CRP)**
*   [[C-Reactive Protein|High-sensitivity C-reactive protein]] (hs-CRP) is a laboratory test that uses nephelometry or immunoturbidimetry to measure very low levels of CRP (1-10 ng/dL). 
*   **Pathophysiology in the Heart:** Atherosclerosis has a known inflammatory component that causes low-grade CRP production. CRP binds selectively to [[Low Density Lipoprotein|LDL]], activating the complement system and participating directly in the atherothrombotic process and plaque formation.
*   **Clinical Utility:** It serves as a strong predictor for future [[Myocardial Infarction)|myocardial infarction]] (MI) and [[Stroke and Rheumatic Heart Disease|stroke]] within the next 12 months, even in patients with normal [[cholesterol]] levels.
*   *Note:* The hs-CRP test is only diagnostically useful for cardiovascular risk assessment when other acute inflammatory conditions (which would cause a massive spike in CRP) are ruled out.

#### Clinical Interpretation of CRP Levels

**Table: Risk Stratification using hs-CRP for Cardiovascular Disease**

| hs-CRP Level | Cardiovascular Risk Assessment | Clinical Recommendation |
| :--- | :--- | :--- |
| **< 1 mg/L** | Low Risk | Single measurement is sufficient. |
| **1 - 3 mg/L** | Borderline / Moderate Risk | Assess serial samples at 1-week intervals. |
| **> 3 mg/L** | High Risk | Indicates high risk for future myocardial infarction; may need active medical intervention (e.g., statin therapy). |
| **> 10 mg/L** | Acute Inflammation | Suggests a significant acute phase reaction (infection/trauma) rather than baseline cardiac pathology; re-evaluate later. |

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
---
