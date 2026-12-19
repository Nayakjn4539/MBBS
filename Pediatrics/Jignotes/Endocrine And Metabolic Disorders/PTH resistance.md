---
status: pending
tags: []
subject: Pediatrics
topic: Endocrine And Metabolic Disorders
up: 392
---

# PTH resistance

### Pseudohypoparathyroidism (PTH Resistance)

[[Pseudohypoparathyroidism]] (PHP) is a rare metabolic disorder characterized by end-organ resistance to the action of [[parathyroid hormone]] (PTH). This resistance results in the classic biochemical picture of [[hypocalcemia]] and [[hyperphosphatemia]], despite high circulating levels of parathyroid hormone.

#### Pathophysiology and Genetics
*   The primary defect is a resistance to PTH at the receptor level in target organs, predominantly the kidneys and bones.
*   It is most commonly caused by an inactivating mutation in the GNAS1 gene, which encodes the stimulatory subunit of the [[G Proteins|G protein]] (Gsa) that mediates the action of the PTH receptor.
*   The defect prevents the normal generation of intracellular [[cyclic AMP]] (cAMP) and the subsequent phosphaturic response when PTH binds to its receptor.

#### Clinical Features
The clinical presentation includes symptoms of low serum calcium along with characteristic physical and neurological features.

**Symptoms of Hypocalcemia:**
*   Tetany, recurrent muscle cramps, and carpopedal spasm.
*   Paraesthesia (described as "pins and needles").
*   **Latent tetany signs:** Positive Chvostek sign (facial muscle twitching when tapping the facial nerve) and Trousseau sign (carpopedal spasm upon inflation of a blood pressure cuff).
*   In neonates: Presents with jitteriness or [[neonatal seizures]].

**Neurological and Ectodermal Findings:**
*   Recurrent convulsions (often misdiagnosed as [[epilepsy]]).
*   Mental retardation / developmental delay.
*   Intracerebral calcification (classically basal ganglia calcification).
*   Delayed secondary dentition, defective enamel, and deformed nails.
*   Loss of hair and development of cataracts (develops later in 50% of cases).

**Albright Hereditary Osteodystrophy (AHO):**
Many patients with PHP (especially Type 1a, which involves maternal transmission of the GNAS1 mutation) exhibit a characteristic physical phenotype known as Albright hereditary osteodystrophy. Features include:
*   [[Short stature]] (dwarfism) and a stocky build.
*   Characteristic round facies.
*   Brachydactyly and brachymetacarpia (shortening of the first, fourth, and fifth metacarpals and metatarsals).
*   Subcutaneous calcification and heterotopic ossification.
*   [[Obesity]].

*Mnemonic to remember AHO features:* **"SHORT"**
*   **S**hort stature / Short 4th and 5th metacarpals
*   **H**eterotopic ossification
*   **O**besity
*   **R**ound face
*   **T**etany (secondary to hypocalcemia)

#### Laboratory Findings and Diagnosis
The diagnosis is established by the characteristic biochemical profile and the lack of response to exogenous PTH administration.

| Parameter | Finding in Pseudohypoparathyroidism |
| :--- | :--- |
| **Serum Calcium** | Low (< 2.25 mmol/L or < 9 mg/dL) |
| **Serum Phosphate** | High (> 2.25 mmol/L or elevated for age) |
| **Parathyroid Hormone (PTH)** | High (markedly elevated) |
| **[[Alkaline Phosphatase]]** | Normal |
| **25-hydroxyvitamin D** | Normal |

*   **PTH Stimulation Test:** Administration of exogenous PTH results in a blunted phosphaturic response and a blunted generation of urinary cyclic AMP (cAMP), confirming target-organ resistance.

> [!warning] Diagram Alert
> Flowchart comparing the biochemical profiles of hypoparathyroidism, pseudohypoparathyroidism, and vitamin D deficiency to aid in differential diagnosis.

#### Treatment and Management
The primary goal of therapy is to normalize serum calcium levels to prevent tetany and convulsions, while avoiding excessive calcium excretion that could damage the kidneys.

*   **Acute Management (Severe Tetany or Seizures):**
    *   Immediate slow intravenous administration of **10% calcium gluconate** (0.3 ml/kg after dilution, given over several minutes under cardiac monitoring). This can be repeated every few hours as necessary.
*   **Long-Term Management:**
    *   **Active Vitamin D Analogs:** Standard [[Vitamin D]] is less effective. Rapid-acting, short half-life analogs are the treatment of choice:
        *   **Alfa-calcidol** (1-alpha-hydroxyvitamin D3) at 50–100 ng/kg/day.
        *   **[[1,25-Dihydroxycholecalciferol|Calcitriol]]** (1,25-dihydroxyvitamin D) at 15 ng/kg/day.
    *   **Monitoring and Titration:** The dose of active Vitamin D must be carefully adjusted to maintain serum calcium in the low-normal range. 
    *   **Complication Prevention:** Overtreatment must be avoided to prevent hypercalciuria (spot urine calcium to creatinine ratio >0.7 mmol/mmol), which can lead to [[nephrocalcinosis]] and renal damage. Patients must also be monitored for the progression of subcutaneous calcification and intracranial calcification.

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
