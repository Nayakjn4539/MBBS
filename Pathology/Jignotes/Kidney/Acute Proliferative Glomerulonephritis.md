---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 681
---

# Acute Proliferative Glomerulonephritis
*(Also commonly known as Poststreptococcal Glomerulonephritis or PSGN)*

#### **Aetiology and Pathogenesis**
*   **Causative Organism:** The disease typically develops after an infection by nephritogenic strains of **Group A beta-hemolytic streptococci**. These particular strains carry a specific M protein virulence factor which makes them highly antigenic.
*   **Antecedent Infection:** The renal condition classically manifests 1 to 4 weeks following a primary streptococcal infection localized to either the [[pharynx]] (pharyngitis/sore throat) or the skin (impetigo). 
*   **Mechanism of Injury:** This is a classic immune complex disease (Type III hypersensitivity reaction). The circulating or locally formed antigen-antibody complexes deposit in the glomeruli. These deposits activate the [[complement system]], causing the consumption of complement components (resulting in hypocomplementaemia) and the localized release of chemotactic factors like C5a. This heavily attracts [[Leukocyte Classification#Neutrophils|neutrophils]], which mediate the direct damage to the glomerular architecture.
*   **Target Antigens:** The specific streptococcal antigens implicated include cytoplasmic components such as endostreptosin.

#### **Clinical Features and Laboratory Findings**
*   **Demographics:** It occurs most frequently in children, typically between the ages of 6 and 10 years.
*   **Clinical Presentation:** Patients usually present with a classic **Acute nephritic syndrome**, which encompasses the following:
    *   **Haematuria:** The urine appears smoky, cola-coloured, or rust-coloured due to red blood cell breakdown. 
    *   **Oliguria:** Markedly reduced urine output.
    *   **Azotaemia:** Elevation of blood urea nitrogen and serum creatinine.
    *   **Hypertension** and **Oedema** (classically starting as periorbital puffiness).
    *   Mild to moderate **[[proteinuria]]**.
*   **Serology & Lab Tests:**
    *   Elevated titers of streptococcal antibodies: **anti-streptolysin O** (ASO), **anti-deoxyribonuclease B** (anti-DNAse B), and **anti-hyaluronidase**.
    *   Reduced serum complement levels (specifically low C3).
    *   Urine microscopy reveals the presence of red cells, pus cells, and diagnostic **red cell casts**.

#### **Morphology of the Kidney**

> [!warning] Diagram Alert
> Illustration comparing a normal glomerulus with acute proliferative glomerulonephritis showing hypercellularity, neutrophil infiltration, and subepithelial humps

*   **Gross Examination (Macroscopy):**
    *   The kidneys are symmetrically enlarged and oedematous, weighing 1.5 to 2 times their normal weight.
    *   The cortical and sectioned surfaces display numerous pinpoint petechial haemorrhages, creating the highly characteristic gross appearance of a **flea-bitten kidney**.

*   **Light Microscopy (LM):**
    *   **Diffuse Involvement:** The pathologic changes affect almost all glomeruli uniformly.
    *   The glomeruli are remarkably enlarged and distinctly hypercellular.
    *   The hypercellularity is driven by the active proliferation of native **mesangial cells** and **[[Mechanisms maintining Fluidity of Blood|endothelial cells]]**, coupled with a dense leucocytic infiltration consisting predominantly of **neutrophils** and some **[[macrophages]]**.

*   **Electron Microscopy (EM):**
    *   The ultrastructural hallmark of the disease is the presence of discrete, irregular, electron-dense deposits located on the epithelial side of the glomerular basement membrane (GBM). 
    *   These deposits are universally referred to as **subepithelial humps**.

*   **Immunofluorescence Microscopy (IFM):**
    *   Demonstrates irregular, granular deposits (often described as having a "lumpy-bumpy" pattern) of **[[IgG#Immunoglobulin G|immunoglobulin G]]** (IgG) and complement component **C3**.
    *   These deposits are scattered along the capillary walls and within the mesangium.

#### **Mnemonic to Remember PSGN**
To easily recall the core facts for exams, use the mnemonic **STREP**:
*   **S** – **Subepithelial humps** (seen on EM)
*   **T** – **Type III hypersensitivity** (immune complex disease)
*   **R** – **Red cell casts** in urine (hallmark of nephritic syndrome)
*   **E** – **Enlarged, hypercellular glomeruli** (seen on LM)
*   **P** – **Pharyngitis / Pyoderma** (impetigo) precedes the renal disease

### **Summary of Pathological Findings in Acute Proliferative Glomerulonephritis**

| Diagnostic Modality | Characteristic Pathological Finding |
| :--- | :--- |
| **Gross Pathology** | Symmetrically enlarged kidneys with cortical petechiae (**flea-bitten kidney**). |
| **Light Microscopy** | Enlarged, hypercellular glomeruli; diffuse proliferation of endothelial cells and mesangial cells; prominent infiltration by neutrophils. |
| **Electron Microscopy** | Irregular, electron-dense **subepithelial humps** on the glomerular basement membrane. |
| **Immunofluorescence** | Irregular, granular deposits of **[[IgG]]** and **C3** along the capillary walls and mesangium. |

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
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
