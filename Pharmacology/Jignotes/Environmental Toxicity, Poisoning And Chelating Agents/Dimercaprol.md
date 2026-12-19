---
status: pending
tags: []
subject: Pharmacology
topic: Environmental Toxicity, Poisoning And Chelating Agents
up: 1376
---
# Dimercaprol

### Dimercaprol (British Anti-Lewisite / BAL)

Dimercaprol, commonly referred to as British anti-Lewisite or BAL, is an essential chelating agent originally developed during World War II to combat the toxic effects of the arsenical war gas Lewisite. It plays a critical role in the emergency management of several types of acute heavy metal poisoning.

#### Mechanism of Action
*   **Target Interaction**: Dimercaprol contains competing sulfhydryl groups that readily bind to circulating heavy metals.
*   **Complex Formation**: It reacts with the heavy metal to form stable, water-soluble, and excretable mercaptides.
*   **Cellular Protection**: By binding the metal itself, it prevents the toxic metal from binding to and inactivating essential cellular sulfhydryl groups present on vital tissue enzymes.

> [!warning] Diagram Alert
> mechanism of heavy metal chelation by dimercaprol forming a mercaptide complex and preventing enzyme inhibition

#### Therapeutic Indications
Dimercaprol is indicated for the acute treatment of specific heavy metal toxicities:
*   **[[Arsenic poisoning]]**: Highly effective as a primary antidote.
*   **[[Mercury poisoning]]**: Effective for acute exposure before tissue damage occurs.
*   **Gold poisoning**: Used to manage severe toxicity from gold-containing pharmaceuticals.
*   **[[Lead poisoning]]**: Used in combination therapy with CaNa2EDTA (Calcium disodium edetate) for severe lead encephalopathy or when blood lead levels (BLLs) are critically high (>100 Âµg/dl). 

#### Pharmacokinetics (ADME)
| Parameter | Description |
| :--- | :--- |
| **Administration Route** | Administered exclusively via deep intramuscular injection. |
| **Formulation** | Prepared as a 100-mg/mL solution utilizing peanut oil as the vehicle. |
| **Absorption** | Rapidly absorbed; peak blood concentrations are achieved within 30 to 60 minutes. |
| **Metabolism & Excretion** | Short half-life. Metabolic degradation and excretion are practically complete within 4 hours. The drug and its chelates are excreted in both urine and [[bile]]. |
| **Tissue Distribution** | Highly lipophilic, allowing it to penetrate [[Cell Membrane\|cell membranes]] efficiently, but this property also allows it to redistribute mobilized metals into the [[central nervous system]]. |

#### Contraindications and Precautions
*   **Peanut Allergy**: Because the medication is formulated in a peanut oil suspension, it is strictly contraindicated in patients with a known hypersensitivity to peanuts.
*   **Chronic Heavy Metal Exposure**: Contraindicated in chronic poisonings. Due to its highly lipophilic nature, dimercaprol can mobilize stored [[lead]] and [[mercury]] from peripheral tissues and deposit them into the brain, potentially exacerbating neurotoxic effects.
*   **Specific Metal Toxicities**: Absolutely contraindicated for use in poisoning by [[iron]], [[cadmium]], or [[selenium]]. The resulting dimercaprol-metal complexes for these specific elements are substantially more toxic to the bodyâ€”specifically causing severe damage to the kidneysâ€”than the unchelated metals themselves.

> **Mnemonic for Contraindicated Metals:**
> ***I C*an't *S*ee** using Dimercaprol!
> **I** = Iron
> **C** = Cadmium
> **S** = Selenium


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
