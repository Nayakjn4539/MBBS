---
status: pending
tags: []
subject: Physiology
topic: Kidney Diseases
up: 395
---

# Chronic renal failure

### Definition and Overview
Chronic renal failure (CRF), also commonly referred to as [[chronic kidney disease]] (CKD), is a pathophysiologic state characterized by the progressive and irreversible loss of renal function developing over a period of months to years. It is defined by a gradual decline in the glomerular filtration rate (GFR) due to the destruction of nephron structure and function. When the GFR falls below 10% of its normal value, the condition progresses to [[Chronic renal failure|end-stage renal disease]] (ESRD) or end-stage renal failure (ESRF), which is life-threatening and requires renal replacement therapy to survive. 

> [!warning] Diagram Alert
> Flowchart showing the progressive loss of nephrons leading to decreased GFR, uremia, and systemic complications in chronic renal failure

### Etiology
CRF can be caused by any condition that destroys the structure and function of the kidney. 

**Mnemonic to remember common causes:** **"DIAGNOSIS"**
*   **D**iabetes mellitus
*   **I**nherited/Congenital (e.g., [[polycystic kidney disease]], [[Alport syndrome]])
*   **A**rterial stenosis ([[Renal Artery Stenosis]])
*   **G**lomerular diseases (e.g., [[IgA nephropathy]])
*   **N**ephritis (Renal interstitial diseases)
*   **O**bstructive uropathy (chronic)
*   **S**ystemic inflammatory diseases (e.g., [[Systemic lupus erythematosus]] (SLE), [[vasculitis]])
*   **I**schemia/**S**clerosis ([[Cardiovascular Diseases|Hypertension]])

| Major Categories | Specific Examples |
| :--- | :--- |
| **Metabolic** | [[Diabetes mellitus]] (most common cause) |
| **Vascular** | Hypertension, Renal artery stenosis |
| **Glomerular** | Glomerular diseases (e.g., IgA nephropathy) |
| **Tubulointerstitial** | Renal interstitial diseases |
| **Genetic/Congenital** | Polycystic kidney disease, Alport syndrome |
| **Systemic/Autoimmune** | Systemic inflammatory diseases (e.g., Systemic lupus erythematosus, vasculitis) |

### Pathophysiology 
1. **Nephron Compensation:** A 50% loss of functioning nephrons reduces GFR by only about 25% because the remaining intact nephrons compensate by increasing their filtration and reabsorptive capacity. However, if the loss of kidney tissue is severe enough, this compensatory mechanism ultimately fails, leading to CKD.
2. **Uremia:** The progressive decline in renal excretion leads to the accumulation of intermediary products of metabolism, known as uremic toxins (including urea and [[Routine urine analysis|creatinine]]), causing a systemic condition known as [[uremia]].
3. **Fluid and Electrolyte Imbalance:** The inability of the kidneys to appropriately clear salt and water with a reduced number of functioning nephrons leads to sodium retention, expanded [[Normal maintenance fluid and electrolyte requirements|extracellular fluid volume]], and increased [[blood pressure]]. 

### Clinical Features & Systemic Complications
The clinical picture of CRF is heavily driven by disturbances in water, electrolyte, and acid-base balance.

*   **[[Metabolic Acidosis]]:** The failing kidney cannot properly excrete metabolically produced non-volatile acids or adequately reclaim/produce bicarbonate. This results in metabolic acidosis, which can manifest clinically with deep, rapid breathing known as Kussmaul respiration.
*   **[[Renal Osteodystrophy]] & [[Secondary Hyperparathyroidism]]:**
    *   The kidneys lose the ability to excrete inorganic phosphate (Pi), leading to [[hyperphosphatemia]]. 
    *   Excess Pi complexes with [[calcium]], reducing ionized plasma calcium levels ([[hypocalcemia]]).
    *   The diseased kidney also has an impaired ability to produce [[Vitamins (Fat Soluble - A, D, E, K)|calcitriol]] (1,25-dihydroxycholecalciferol), the active form of vitamin D3, leading to decreased intestinal calcium absorption, further worsening hypocalcemia.
    *   Low calcium levels chronically stimulate the parathyroid glands, causing secondary hyperparathyroidism and increased bone resorption with fibrous tissue replacement (renal osteodystrophy).
    *   This state can also lead to metastatic calcifications, where Ca++ and Pi precipitate in arteries, soft tissues, and viscera (such as the heart, causing myocardial failure).
*   **[[Definition and Classification of Anemia|Anemia]]:** The kidneys are the primary source of [[erythropoietin]], a hormone that stimulates red blood cell formation in the bone marrow. Progressive loss of kidney function reduces erythropoietin production, resulting in chronic anemia.
*   **Urinary Abnormalities:** The urine may contain proteins ([[proteinuria]]), leukocytes, red blood cells, and casts (proteinaceous material precipitated in the tubules). The kidney also loses its ability to appropriately concentrate or dilute the urine.

### Diagnosis
*   **Glomerular Filtration Rate (GFR):** A fall in GFR is a primary indicator of kidney disease. It is often estimated in the clinical setting using the plasma creatinine concentration ($PCr$), which is inversely related to GFR. 
*   **Estimated GFR (eGFR):** Clinical calculators determine eGFR by considering plasma creatinine alongside age, sex, body size, and race.
*   **Urinalysis:** Used to detect proteinuria, which is a common finding due to increased permeability of glomerular capillaries.

### Management and Treatment
The primary goals are identifying the underlying renal disease, mitigating precipitating factors, and preventing further renal damage. 

#### Conservative Management
1. **Underlying Disease Control:** Promptly treat diabetes mellitus and hypertension to slow disease progression. Fluid and electrolyte balance must be rigorously maintained.
2. **Acid-Base Correction:** Metabolic acidosis is corrected through the administration of isotonic sodium bicarbonate.
3. **Bone and Mineral Management:** 
    *   Implementation of a low-phosphate diet.
    *   Administration of a phosphate binder (agents that form insoluble Pi salts in the GI tract, preventing absorption).
    *   Supplementation with calcium and calcitriol to increase plasma calcium levels and suppress PTH.
4. **Anemia Treatment:** Administration of erythropoiesis-stimulating agents (e.g., recombinant human erythropoietin).

#### Renal Replacement Therapy (RRT)
When CRF progresses to end-stage renal disease and uremia becomes life-threatening, RRT is instituted.
*   **[[Dialysis]]:** 
    *   *Hemodialysis:* The patient's blood is pumped through an extracorporeal artificial kidney, allowing metabolic waste products and excess fluid to diffuse across a semipermeable membrane into a dialysis solution. 
    *   *[[Peritoneal Dialysis]]:* Uses the patient's own peritoneal membrane as the dialyzing surface; dialysis solution is introduced into the abdominal cavity, where toxins diffuse into it before the fluid is drained.
*   **[[Kidney Transplantation]]:** The treatment of choice for ESRD. Successful transplantation of a single donor kidney restores function sufficiently to maintain normal fluid and electrolyte homeostasis. It requires ongoing [[immunosuppressive therapy]] to prevent acute rejection, which carries risks of infection and certain cancers.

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
