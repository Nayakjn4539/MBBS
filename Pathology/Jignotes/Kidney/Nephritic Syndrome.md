---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 680
---

# Nephritic Syndrome

**Nephritic Syndrome** (also known as **[[Nephritic Syndrome|Acute Nephritic Syndrome]]**) is a clinical complex of glomerular diseases characterized by acute inflammatory injury to the glomeruli. This inflammatory damage leads to the rupture of glomerular capillaries, resulting in the leakage of red blood cells and proteins into the urinary space. 

#### Cardinal Clinical Features
To remember the classic presentation of Nephritic Syndrome, use the mnemonic **PHAROH**:
*   **P** – **[[Proteinuria]]** (variable, typically sub-nephrotic, i.e., < 3.5 g/day).
*   **H** – **[[Haematuria]]** (macroscopic or microscopic, classically presenting with dysmorphic red cells).
*   **A** – **Azotaemia** (elevation of blood urea nitrogen and serum creatinine).
*   **R** – **RBC casts** (diagnostic of glomerular bleeding).
*   **O** – **Oliguria** (reduced urine output due to decreased glomerular filtration rate).
*   **H** – **[[Cardiovascular Diseases|Hypertension]]** (fluid and salt retention due to reduced filtration).

> [!warning] Diagram Alert
> Flowchart showing the pathogenesis of Nephritic Syndrome, starting from glomerular immune complex deposition to capillary inflammation, endothelial damage, RBC leakage (causing haematuria and RBC casts), and decreased GFR (causing oliguria, azotaemia, fluid retention, and hypertension).

---

### Major Causes of Nephritic Syndrome

#### 1. [[Acute Proliferative Glomerulonephritis]] / Post-Streptococcal Glomerulonephritis (PSGN)
This is the classic prototype of acute nephritic syndrome.
*   **Aetiology:** Typically appears 1 to 4 weeks after a streptococcal infection of the pharynx or skin (e.g., impetigo) by nephritogenic strains of *[[Streptococcus pyogenes]]* carrying the M protein virulence factor. It is most frequent in children aged 6 to 10 years.
*   **Pathogenesis:** An immune complex disease where circulating or locally formed antigen-antibody complexes deposit in the glomeruli, activating the [[complement system]] and attracting [[Leukocyte Classification#Neutrophils|neutrophils]].
*   **Morphology:**
    *   *Gross:* Symmetrically enlarged kidneys with petechial haemorrhages, classically described as the **"flea-bitten kidney"**.
    *   *Light Microscopy (LM):* Diffuse hypercellularity and enlargement of glomerular tufts due to the proliferation of endothelial and mesangial cells, accompanied by intense leucocytic infiltration (neutrophils and monocytes).
    *   *Electron Microscopy (EM):* Characteristic highly electron-dense **subepithelial humps**.
    *   *Immunofluorescence (IF):* Irregular, granular deposits of [[IgG]] and C3 along the capillary walls and mesangium, often giving a **"starry sky" appearance**.

#### 2. Rapidly Progressive Glomerulonephritis (RPGN)
RPGN is a severe clinical syndrome featuring rapid, progressive loss of renal function (within weeks to months) and severe oliguria. 
*   **Pathological Hallmark:** The defining histological feature is **crescent formation** in Bowman's space (extracapillary proliferation), composed of proliferating parietal epithelial cells and infiltrating [[macrophages]]. 
*   **Classification:** 
    *   **Type I RPGN (Anti-GBM disease):** Antibodies directed against fixed intrinsic tissue antigens in the glomerular basement membrane (noncollagenous domain of the alpha-3 chain of collagen type IV). IF shows a linear pattern of IgG/C3. When associated with pulmonary haemorrhage, it is known as [[Goodpasture syndrome]].
    *   **Type II RPGN (Immune Complex disease):** Complication of any immune-complex nephritides (e.g., PSGN, [[Systemic lupus erythematosus]], [[IgA nephropathy]]). IF shows a granular pattern.
    *   **Type III RPGN (Pauci-immune RPGN):** Lack of anti-GBM or immune complexes on IF (negative IF). Strongly associated with antineutrophil cytoplasmic antibodies ([[Vasculitis|ANCA]]), such as in [[Wegener granulomatosis]] (c-ANCA positive) or [[Microscopic polyangiitis]] (p-ANCA positive).

#### 3. [[Lupus Nephritis]] (Class IV)
*   **Pathogenesis:** A secondary glomerular disease caused by Systemic lupus erythematosus (SLE). 
*   **Morphology:** **Class IV ([[Diffuse proliferative glomerulonephritis]])** is the most common and severe form, presenting clinically with nephritic syndrome, haematuria, and proteinuria.
    *   *LM:* Diffuse proliferation with characteristic **wire loop lesions** (representing extensive subendothelial immune complex deposits).
    *   *IF:* **Full house effect** (granular positivity for IgG, IgA, IgM, C3, and C1q).

#### 4. IgA Nephropathy (Berger Disease)
*   **Clinical Features:** Characterised by recurrent episodes of macroscopic or microscopic haematuria, often following a respiratory or gastrointestinal infection. 
*   **Pathology:** Abnormal, under-galactosylated [[IgA]] deposits in the mesangium, leading to alternate pathway complement activation. IF confirms diagnostic mesangial IgA deposits.

#### 5. [[Alport Syndrome]]
*   **Pathogenesis:** An inherited disorder (most commonly X-linked dominant) caused by mutations in genes encoding the alpha-3, alpha-4, or alpha-5 chains of collagen type IV. 
*   **Clinical Triad:** Haematuria (nephritic presentation), [[sensorineural deafness]], and eye disorders (e.g., anterior lenticonus).
*   **Morphology:** EM shows a highly characteristic **basket-weave appearance** (irregular thickening, thinning, and splitting of the glomerular basement membrane).

---

### Differentiating Nephritic vs. Nephrotic Syndromes

While both represent patterns of glomerular injury, their underlying pathophysiology dictates vastly different clinical presentations. 

| Feature | Nephritic Syndrome | [[General Medicine/Jignotes/Renal/Nephrotic Syndrome]] |
| :--- | :--- | :--- |
| **Pathogenesis** | Glomerular inflammation and capillary rupture. | Glomerular podocyte/basement membrane damage causing high permeability. |
| **Proteinuria** | Variable, typically sub-nephrotic (< 3.5 g/day). | Massive and severe (> 3.5 g/day). |
| **Haematuria** | Hallmark (Gross or microscopic) with RBC casts. | Absent or microscopic (No RBC casts). |
| **Oedema** | Mild to moderate (due to salt & water retention). | Severe / Anasarca (due to hypoalbuminaemia). |
| **Hypertension** | Typically present and pronounced. | Generally absent or mild. |
| **Other Findings** | Oliguria, Azotaemia. | Hyperlipidaemia, Lipiduria. |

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
