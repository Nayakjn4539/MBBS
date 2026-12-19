---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 727
---

# Obstructive Uropathy

Obstructive uropathy refers to the structural or functional hindrance of normal urine flow anywhere along the [[Pharmacological Actions and Adverse Effects of Direct Agonists of Cholinergics#Urinary Tract|urinary tract]], from the renal pelvis to the [[urethra]]. This blockage leads to upstream fluid back-pressure, causing progressive damage to the [[nephron]] and tubulointerstitial tissues, eventually culminating in [[chronic renal failure]]. 

#### Etiology of Urinary Tract Obstruction
The causes of obstruction can be classified based on their anatomical location relative to the urinary tract wall:

1. **Intraluminal Causes (Within the lumen):**
   * Urinary calculi (Stones)
   * Blood clots
   * Sloughed renal papillae (seen in [[NSAID-Associated Nephropathy#Renal Papillary Necrosis|renal papillary necrosis]])
2. **Intramural Causes (Within the wall):**
   * Ureteric strictures or urethral strictures
   * Congenital malformations such as pelviureteric junction obstruction 
   * Urothelial tumours (e.g., transitional cell carcinoma)
3. **Extramural Causes (External compression):**
   * [[Benign prostatic hyperplasia]] (BPH)
   * Prostatic carcinoma
   * Pelvic tumours (e.g., cervical carcinoma, ovarian tumours)
   * Pregnancy
   * Retroperitoneal fibrosis

> **Mnemonic for Causes of Obstruction: B-P-S-T-S**
> * **B**lood clots
> * **P**rostate enlargement (BPH/Cancer)
> * **S**tones
> * **T**umours
> * **S**trictures

#### Pathophysiology and Consequences
Chronic obstruction in the urinary tract sets off a cascade of detrimental haemodynamic and structural changes within the kidney.

> [!warning] Diagram Alert
> flowchart showing the sequence of events from urinary tract obstruction to increased intrapelvic pressure, leading to tubulointerstitial damage, hydronephrosis, and eventually chronic renal failure

* **Increased Intrapelvic Pressure:** Obstruction impedes urine outflow, leading to fluid pooling and increased hydrostatic pressure within the pelvicalyceal system.
* **Tubulointerstitial Injury:** The back-pressure is transmitted to the renal tubules, causing tubular dilation and secondary tubulointerstitial inflammation.
* **Vascular Compromise:** High tissue pressure compresses the thin-walled renal vasculature (especially in the medulla), leading to renal ischaemia and subsequent necrosis of renal tissue.
* **Hydronephrosis:** Progressive dilation of the renal pelvis and renal calyces, accompanied by renal parenchymal atrophy.
* **End-Stage Disease:** If the obstruction is bilateral or involves a solitary functioning kidney, the progressive loss of functional nephrons results in chronic renal failure.

#### Major Clinical Examples

##### 1. Urolithiasis (Renal Stones)
[[Urolithiasis]] is a primary intraluminal cause of obstructive uropathy. Precipitation of urinary solutes leads to stone formation. 

| Type of Calculi | Incidence | Etiology / Risk Factors | Pathogenesis & Gross Morphology |
| :--- | :--- | :--- | :--- |
| **Calcium stones** | 75–80% | Idiopathic, hypercalciuria, hypercalcaemia, hyperoxaluria, primary hyperthyroidism | Formed by super saturation of calcium ions in urine (usually alkaline pH). Appear as small, smooth contours or irregular jagged masses of spicules. |
| **Struvite stones** | 10–15% | Urinary tract infection by urease-producing organisms (e.g., *Proteus*) | Urease converts urea to ammonia, causing highly alkaline urine. Form large, solitary, branching structures known as stag-horn calculi. |
| **Uric acid stones** | 6% | [[Gout and Hyperuricemia\|Gout]], dehydration, malignant tumours, idiopathic | Formed in acidic urine due to decreased solubility of uric acid. Appear smooth, yellow to brownish, hard, and multiple. They are typically radiolucent. |

##### 2. Benign Prostatic Hyperplasia (BPH)
An extremely common extramural cause of obstruction in older men. 
* **Pathology:** Hyperplasia of prostatic stromal cells and [[Simple diffusion|epithelial cells]] specifically within the transitional zone and inner periurethral zone.
* **Mechanism of Obstruction:** The hyperplastic discrete nodules compress the prostatic urethra, leading to increased resistance to urine flow, poor bladder emptying, and upstream retrograde pressure.

#### Clinical Features and Complications
The clinical presentation depends largely on whether the obstruction is acute or chronic, unilateral or bilateral, and partial or complete.
* **Pain:** Acute obstruction (e.g., from a shifting stone) causes severe flank pain radiating to the groin (renal colic).
* **Urinary Output Changes:** Bilateral complete obstruction manifests as anuria. Partial obstruction can present paradoxically as polyuria due to impaired tubular concentrating ability.
* **[[Haematuria]]:** Often seen with urinary calculi or urothelial tumours.
* **Infections:** Stasis of urine strongly predisposes the patient to secondary infections, increasing the risk of [[acute pyelonephritis]] or pyonephrosis.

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
