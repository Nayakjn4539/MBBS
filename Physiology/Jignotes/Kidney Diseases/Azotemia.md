---
status: pending
tags: []
subject: Biochemistry
topic: Kidney Diseases
up: 401.1
Date: 2026-07-01
Time: 07:08
video link:
---
# Azotemia
**Azotemia** is a biochemical abnormality defined as the accumulation of non-protein nitrogenous (NPN) waste products in the blood, primarily **blood urea nitrogen (BUN)** and **serum creatinine**. It is the clinical hallmark of acute and chronic kidney injury. While azotemia refers strictly to the biochemical elevation of these markers, **uremia** is the clinical syndrome that develops when severe azotemia is accompanied by systemic signs and symptoms of multiorgan dysfunction.

Azotemia is classically categorized into three distinct pathophysiologic groups based on the underlying etiology: **prerenal**, **intrarenal (intrinsic)**, and **postrenal**. 

---

## Classification and Pathophysiology

### 1. Prerenal Azotemia
Prerenal azotemia accounts for 40 to 80% of cases of acute kidney injury and is caused by inadequate renal perfusion. Because the renal parenchyma remains structurally intact, the condition is usually rapidly reversible upon restoration of adequate blood flow.
*   **Pathogenesis**: A decrease in renal blood flow leads to a sharp decline in the glomerular filtration rate (GFR). In response to perceived hypovolemia, the renin-angiotensin-aldosterone system (RAAS) and antidiuretic hormone (ADH) pathways are activated. The intact renal tubules avidly reabsorb sodium and water to restore intravascular volume. Urea is disproportionately reabsorbed along with water, while creatinine is not, leading to a characteristic disproportionate rise in BUN compared to creatinine.
*   **Common Causes**: 
    *   *True volume depletion*: Hemorrhage, gastrointestinal fluid loss (vomiting, severe diarrhea), excessive sweating, burns, and overly aggressive diuretic therapy.
    *   *Decreased effective circulating volume*: Congestive heart failure, hepatic cirrhosis (splanchnic pooling), and nephrotic syndrome.
    *   *Impaired renal autoregulation*: Nonsteroidal anti-inflammatory drugs (NSAIDs) which block afferent arteriole vasodilation, and ACE inhibitors/ARBs which block efferent arteriole vasoconstriction.

### 2. Intrarenal (Intrinsic) Azotemia
Intrinsic azotemia results from direct structural damage to the renal parenchyma, which can involve the tubules, glomeruli, interstitium, or intrarenal vasculature.
*   **Pathogenesis**: The most common manifestation is **Acute Tubular Necrosis (ATN)**. Due to cellular injury and necrosis, the tubules lose their capacity to selectively concentrate urine and reabsorb sodium and BUN. Consequently, the reabsorption of both sodium and urea drops significantly, and necrotic cellular debris sloughs off to form characteristic casts that obstruct the tubular lumen.
*   **Common Causes**:
    *   *Ischemic ATN*: Prolonged, uncorrected prerenal azotemia or profound shock.
    *   *Nephrotoxic ATN*: Exogenous toxins (aminoglycosides, cisplatin, radiographic contrast media) or endogenous toxins (myoglobin from rhabdomyolysis, hemoglobin from hemolysis, or uric acid from tumor lysis syndrome).
    *   *Other intrinsic damage*: Acute glomerulonephritis, allergic interstitial nephritis, and thrombotic microangiopathies (e.g., Hemolytic Uremic Syndrome).

### 3. Postrenal Azotemia
Postrenal azotemia is caused by an obstruction to the outflow of urine anywhere along the urinary tract, from the renal pelvis to the urethra.
*   **Pathogenesis**: 
    *   *Early Stage*: The physical blockage increases retrograde hydrostatic pressure within the tubules, opposing glomerular filtration and lowering the GFR. Increased tubular pressure forces BUN to diffuse back into the bloodstream, resulting in an elevated BUN:Creatinine ratio, while sodium reabsorption remains relatively intact. *Normal BUN:Creatinine Ratio is 10:1 to 20:1*
    *   *Late Stage*: With prolonged obstruction, the sustained high pressure inflicts structural damage on the tubular epithelial cells, eventually impairing sodium and water reabsorption, mimicking the laboratory profile of intrinsic ATN.
*   **Common Causes**: Benign prostatic hyperplasia (BPH), prostate or cervical cancer, bilateral renal calculi, retroperitoneal fibrosis, and obstructed Foley catheters.

---

## Laboratory Diagnosis and Biomarkers

Differentiating the cause of azotemia relies heavily on the analysis of serum chemistry and urinary indices. 
### Fractional Excretion of Sodium (FENa)
The FENa is the most sensitive diagnostic tool for differentiating prerenal azotemia from intrinsic ATN in oliguric patients. It calculates the percentage of filtered sodium that is ultimately excreted in the urine. 

$$
FENa = \frac{U_{Na} \times P_{Cr}}{P_{Na} \times U_{Cr}} \times 100 \%
$$
*(Where $U_{Na}$ = Urine Sodium, $P_{Cr}$ = Plasma Creatinine, $P_{Na}$ = Plasma Sodium, $U_{Cr}$ = Urine Creatinine)*

*   **FENa < 1\%**: Strongly suggests prerenal azotemia. The kidneys are functioning normally and are avidly holding onto sodium to restore volume.
*   **FENa > 1\% to 2\%**: Suggests intrinsic renal failure (ATN). The damaged tubules are unable to reabsorb filtered sodium. 

### Diagnostic Urine Sediment
The microscopic evaluation of urinary sediment provides vital etiologic clues:
*   **Prerenal**: Normal, bland sediment or transparent *hyaline casts*.
*   **Acute Tubular Necrosis (ATN)**: Pigmented *muddy brown granular casts* and renal tubular epithelial cell casts.
*   **Acute Glomerulonephritis**: Dysmorphic red blood cells (RBCs) and *RBC casts*.
*   **Acute Interstitial Nephritis**: White blood cell (WBC) casts and urinary eosinophils.

>[!Warning] Diagram alert: 
>Flowchart showing the diagnostic approach to azotemia, branching into prerenal, intrinsic, and postrenal causes based on BUN/Creatinine ratios, FENa percentages, urine osmolality, and urinary sediment findings
```mermaid
graph TD
    A[Azotemia: Elevated BUN & Creatinine] --> B{Renal Ultrasound / Clinical Context}

    B -->|Hydronephrosis / Obstruction| C[Postrenal Azotemia]
    C --> C1["BUN/Cr Ratio: > 15:1 (early) / < 15:1 (late)"]
    C --> C2["FENa: < 1% (early) / > 2% (late)"]
    C --> C3["Urine Osmolality: > 500 mOsm/kg (early) / < 500 mOsm/kg (late)"]
    C --> C4["Urinary Sediment: Normal, or RBCs / WBCs / Crystals"]

    B -->|No Obstruction / Intact Parenchyma| D{Evaluate Urine Indices & Sediment}

    D -->|Decreased Renal Perfusion| E[Prerenal Azotemia]
    E --> E1["BUN/Cr Ratio: > 20:1"]
    E --> E2["FENa: < 1%"]
    E --> E3["Urine Osmolality: > 500 mOsm/kg"]
    E --> E4["Urinary Sediment: Normal or Hyaline Casts"]

    D -->|Renal Parenchymal Damage| F[Intrinsic Renal Azotemia]
    F --> F1["BUN/Cr Ratio: < 10:1 to 15:1"]
    F --> F2["FENa: > 1% (often > 2% in ATN)"]
    F --> F3["Urine Osmolality: < 350 mOsm/kg"]
    F --> F4{Urinary Sediment Findings}

    F4 -->|Muddy brown granular casts, epithelial cell casts| G[Acute Tubular Necrosis]
    F4 -->|RBC casts, dysmorphic RBCs, heavy proteinuria| H[Glomerulonephritis / Vasculitis]
    F4 -->|WBC casts, eosinophils, sterile pyuria| I[Acute Interstitial Nephritis]
```
### Differential Diagnostic Table

| Diagnostic Index | Prerenal Azotemia | Intrarenal (ATN) | Postrenal (Early) | Postrenal (Late) |
| :--- | :--- | :--- | :--- | :--- |
| **BUN / Creatinine Ratio** | > 20:1 | < 15:1 | > 15:1 | < 15:1 |
| **Urine Sodium ($U_{Na}$)** | < 20 mEq/L | > 40 mEq/L | < 20 mEq/L | > 40 mEq/L |
| **Fractional Excretion of Sodium (FENa)** | < 1\% | > 1\% to 2\% | < 1\% | > 1\% to 2\% |
| **Urine Osmolality** | > 500 mOsm/kg | < 350 mOsm/kg | > 500 mOsm/kg | < 350 mOsm/kg |
| **Urine Specific Gravity** | > 1.018 | $\sim$ 1.010 (Isosthenuria) | Variable | $\sim$ 1.010 |

---

## Progression to Uremic Syndrome

If azotemia progresses unchecked and renal function continues to deteriorate (typically when GFR falls below 15 mL/min), patients will develop **uremia**—the terminal, symptomatic manifestation of kidney failure. Uremia indicates the systemic toxicity caused by the retention of nitrogenous wastes, electrolytes, and unmeasured organic anions. 

**Clinical Manifestations of Uremia:**
*   **Neurological**: Altered mental status, confusion, lethargy, asterixis (flapping tremor), myoclonus, seizures, and uremic encephalopathy.
*   **Gastrointestinal**: Uremic fetor (ammonia-like or fishy breath odor), anorexia, nausea, vomiting, and dysgeusia (metallic taste).
*   **Cardiovascular and Pulmonary**: Fluid overload leading to pulmonary edema, congestive heart failure, systemic hypertension, and uremic pericarditis (presents with a pericardial friction rub).
*   **Hematological**: Normocytic normochromic anemia (due to absent erythropoietin production) and bleeding diathesis secondary to uremic platelet dysfunction.
*   **Dermatological**: Intense pruritus, sallow-yellow skin discoloration (urochrome deposition), and in late, profound stages, "uremic frost" from urea crystallizing in sweat.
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
