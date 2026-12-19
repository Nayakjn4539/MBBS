---
status: pending
tags: []
subject: Pediatrics
topic: Fluid And Electrolyte Disturbance
up: 54
---

# Hypomagnesemia

### Physiology of Magnesium
[[Magnesium]] is the third-most abundant intracellular cation in the body, primarily located within muscle and liver cells. It plays a crucial role in several physiological processes:
*   Energy transfer and storage.
*   [[Metabolic Changes During Lactation#Protein Metabolism|Protein metabolism]], [[Metabolic Profile of Adipose Tissue#Carbohydrate Metabolism|carbohydrate metabolism]], and fat metabolism.
*   Regulation of PTH secretion (Parathyroid Hormone).
*   Maintenance of normal cell membrane function and nerve conduction.

Absorption primarily occurs in the small intestine via paracellular passive transport and transcellular active transport involving TRPM6 channels and TRPM7 channels. Renal excretion is the chief regulator of balance, with 70% of reabsorption occurring in the thick ascending loop of Henle via Claudin channels, and the remainder in the proximal and distal tubules.

---

### Etiology of Hypomagnesemia
Hypomagnesemia is caused by decreased intake, intracellular shifts, or increased losses from the gastrointestinal (GI) tract or kidneys. 

**Decreased Intake / Stores**
*   Protein-energy malnutrition (e.g., Severe Acute Malnutrition).
*   Dietary lack (diets heavily reliant on processed or junk foods which eliminate magnesium).

**Gastrointestinal Losses**
*   Acute gastroenteritis, diarrhea, or vomiting.
*   Nasogastric suction (lower GI fluids contain higher magnesium concentrations).
*   Intestinal malabsorption or continuous suction through fistulae.

**Renal Losses**
*   **Tubular Disorders:** Gitelman syndrome, Bartter syndrome, or familial hypomagnesemia-hypercalciuria-nephrocalcinosis. 
*   **Medications:** Chronic use of [[thiazide diuretics]], [[loop diuretics]], [[aminoglycosides]], [[proton pump inhibitors]], calcineurin inhibitors, and [[cisplatin]] or carboplatin.
*   **Other Renal Causes:** Recovery phase of [[Acute kidney Injury|acute tubular necrosis]].
*   **Genetic Mutations:** Variations in CASR, CLCKNB, KCNJ10, TRPM6, HNF1B, and others directly impair renal reabsorption or intestinal uptake.

**Associated Electrolyte Disturbances**
Hypomagnesemia is notorious for causing concurrent refractory electrolyte imbalances:
*   **[[Hypocalcemia]]:** Low magnesium inhibits PTH activity and secretion.
*   **[[Hypokalemia]]:** Low magnesium removes the inhibition on ROMK channels in the kidney, leading to excessive potassium wasting.

---

### Clinical Manifestations
Symptomatic magnesium depletion typically manifests when serum levels drop below 1.2 mg/dL. The clinical picture closely mirrors hypocalcemia.

**Neuromuscular Manifestations**
*   Muscle weakness and tremors.
*   [[Seizures]] and paresthesias.
*   Tetany and signs of latent tetany (positive Chvostek sign and Trousseau sign).
*   Vertigo, ataxia, and [[nystagmus]].
*   Athetoid or choreiform movements.

**Cardiovascular Manifestations**
*   Electrocardiogram (ECG) abnormalities: Prolonged PR and QT intervals, nonspecific T wave changes, and prominent U waves.
*   Life-threatening arrhythmias: Torsades de pointes, atrial tachycardia, and [[atrial fibrillation]].

> **Mnemonic for Hypomagnesemia:** **MAGNESIUM**
> **M** - Motor weakness / Malnutrition
> **A** - Arrhythmias (Torsades de pointes)
> **G** - GI losses (diarrhea/vomiting)
> **N** - Nystagmus
> **E** - ECG changes (prolonged PR, QT, U waves)
> **S** - Seizures / Spasms
> **I** - Irritability / Inhibition of PTH
> **U** - Unresponsive Hypokalemia/Hypocalcemia (until Mg is fixed)
> **M** - Medications (diuretics, aminoglycosides)

> [!warning] Diagram Alert
> Flowchart detailing the interplay between Hypomagnesemia, Hypocalcemia, and Hypokalemia, showing the inhibition of PTH and lack of inhibition on ROMK channels

---

### Management and Treatment

Treatment is dictated by the severity of symptoms and the ability of the patient to tolerate oral intake. 

| Patient Status | Treatment Regimen | Important Clinical Notes |
| :--- | :--- | :--- |
| **Symptomatic** (Severe) | IV infusion of **[[Magnesium sulfate]]** (50% solution) at 25–50 mg/kg/dose. <br>*(Equivalent to 2.5–5.0 mg/kg of elemental magnesium)*. | - Repeat every 6 hours for 2–3 doses.<br>- Dilute in normal saline (5-10x volume) and infuse slowly. <br>- Keep **Calcium gluconate** available as an antidote in case of hypermagnesemia/respiratory depression. |
| **Asymptomatic** (Mild) | Oral **Magnesium supplements**. <br>- Mild: 2-4 tablets (5-7 mEq/tab) daily in divided doses. <br>- Severe but asymptomatic: up to 6-8 tablets daily. | - Sustained-release preparations are highly preferred to prevent GI distress and diarrhea. |

**Key Considerations in Management:**
1.  **Electrolyte Co-management:** Always correct concurrent hypokalemia and hypocalcemia. Remember that hypocalcemia secondary to magnesium deficiency will *not* resolve until the magnesium deficit is fully corrected.
2.  **Renal Wasting:** In patients with conditions like Gitelman syndrome or chronic diuretic requirements, using magnesium-sparing diuretics such as spironolactone or amiloride can help reduce ongoing renal losses.
3.  **Chronic Kidney Disease (CKD):** Dosages must be cautiously reduced in children with underlying kidney impairment to prevent iatrogenic [[hypermagnesemia]].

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
