---
status: pending
tags: []
subject: Biochemistry
topic: Heavy Metal Poisoning
up: 706
---

# Arsenic Toxicity

### Sources of Exposure
Arsenic toxicity is a significant form of heavy metal poisoning that can occur through both environmental and occupational exposure. Common sources include:
*   [[Pesticides]], [[fungicides]], fruit sprays, and rat poisons.
*   Contaminated groundwater or well water (e.g., endemic cases reported in regions like the Malda district of West Bengal).

*Note: Inorganic arsenic compounds are generally more toxic than trivalent or pentavalent organic arsenic compounds.*

### Biochemical Mechanism of Toxicity
Arsenic acts as a potent metabolic poison by disrupting multiple critical cellular pathways, particularly those involved in energy production. 

> [!warning] Diagram Alert
> flowchart showing the inhibition of pyruvate dehydrogenase and alpha-ketoglutarate dehydrogenase complexes by arsenite binding to lipoic acid, leading to decreased atp production and cellular death

**1. Inhibition of Lipoic Acid-Dependent Enzymes**
The trivalent form of arsenic (arsenite) exerts its primary toxic effect by forming a highly stable complex with the sulfhydryl groups (-SH) of lipoic acid. This renders the coenzyme unavailable, potently inhibiting several crucial multi-enzyme complexes:
*   Pyruvate dehydrogenase (PDH)
*   [[Alpha-ketoglutarate dehydrogenase]]
*   Branched-chain alpha-keto acid dehydrogenase

**2. Disruption of Glycolysis and ATP Generation**
*   The pentavalent form of arsenic (arsenate) specifically interferes with [[glycolysis]] at the glyceraldehyde 3-phosphate step, which subsequently decreases ATP production.
*   Overall, arsenic functions as a metabolic uncoupler, causing the coagulation of cellular proteins and a complete blockade of ATP generation.

**3. Alteration of Heme Synthesis**
*   Arsenic exposure leads to an acquired porphyria. It disrupts standard porphyrin metabolism, resulting in the excessive urinary excretion of coproporphyrin type III.

### Clinical Manifestations
The presentation of [[arsenic poisoning]] ranges from acute, life-threatening symptoms to chronic, insidious organ damage. Metabolic blockade leads to the massive accumulation of [[pyruvate]] and lactate, triggering severe neurological and systemic disturbances.

| System/Category | Clinical Features |
| :--- | :--- |
| **Neurological** | Dizziness, paralysis, [[Rabies\|encephalitis]], cramps, and ultimately death. |
| **Hematological** | Severe [[Pre-Hepatic Jaundice\|intravascular hemolysis]] leading to hemoglobinemia and hemoglobinuria. Can also present with late-stage [[agranulocytosis]]. |
| **Hepatic & Gastrointestinal** | Development of hepatitis and [[jaundice]]; chills and gastrointestinal distress. |
| **Systemic** | Acute anaphylactic reactions, profound energy depletion, and multiorgan failure. |

### Diagnosis
*   **Tissue Analysis:** Chronic arsenic poisoning is best diagnosed by determining the concentration of arsenic in the patient's [[hair]] and [[Nail#Nails|nails]].
*   **Clinical Value:** Arsenic deposits and remains detectable in these tissues for long intervals following the initial poisoning event. A normal individual has approximately 0.5 mg of arsenic per 1 kg of hair, whereas a chronically exposed individual may have concentrations up to 100 times this amount.

### Treatment and Management
The cornerstone of treating heavy metal toxicity, including arsenic, involves chelation therapy to free the bound enzymes. 

**Antidote Administration:**
*   **Drug of Choice:** British Anti-Lewisite (BAL), also known chemically as 2,3-mercaptopropanol or [[dimercaprol]].
*   **Mechanism of Action:** British Anti-Lewisite has a significantly higher affinity for heavy metals than the body's native enzymes. It functions by pulling the toxic arsenic ions away from the sulfhydryl groups of the patient's enzymes, forming a stable, non-toxic complex that is subsequently and readily excreted in the urine. 

### Mnemonic to Remember Arsenic Toxicity: "A-R-S-E-N-I-C"
*   **A** - ATP generation is blocked / Agranulocytosis
*   **R** - Rat poisons & agricultural sprays are common sources
*   **S** - Sulfhydryl groups (-SH) and lipoic acid are targeted
*   **E** - Encephalitis / [[Enzyme|Enzymes]] inhibited (PDH, alpha-KGDH)
*   **N** - Nails and hair used for definitive diagnosis
*   **I** - Intravascular hemolysis
*   **C** - Coproporphyrin type III elevated in urine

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
