---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1076
---

# Schwannomatosis

### Schwannoma (Neurilemmoma) and Associated Syndromes

Schwannoma (also known as neurilemmoma) is a benign neural tumor arising from [[Leprosy|Schwann cells]], which are neural crest-derived cells responsible for producing the myelin sheath in the [[peripheral nervous system]]. The condition of developing multiple such tumors is strongly associated with specific genetic syndromes, most notably [[Neurofibromatosis type 2]] (NF2). 

#### Aetiology and Pathogenesis
*   **Cell of Origin:** Schwann cells of the cranial or spinal nerves.
*   **Genetic Association:** Strongly associated with mutations in the NF2 gene located on chromosome 22. 
*   **Sporadic vs. Syndromic:** 
    *   **Sporadic:** Usually presents as a solitary tumor in adults.
    *   **Syndromic (NF2):** Presence of bilateral [[Schwannomas]] involving the vestibulocochlear nerve is the hallmark of Neurofibromatosis type 2.

#### Clinical Presentation
*   **Most Common Location:** The cerebellopontine angle, specifically involving the vestibular branch of cranial nerve VIII (vestibulocochlear nerve). 
*   **Other Sites:** Spinal nerve roots, peripheral nerves, and extradural sites.
*   **Symptoms:** When involving CN VIII, patients typically present with [[tinnitus]] (ringing in the ears) and unilateral or bilateral [[sensorineural hearing loss]]. 

> [!warning] Diagram Alert
> An anatomical diagram of the brainstem and cerebellopontine angle showing a mass compressing cranial nerve VIII.

#### Gross Morphology
*   **Appearance:** Forms a firm, well-circumscribed, and encapsulated solid mass.
*   **Relationship to Nerve:** The tumor typically produces an eccentric enlargement of the nerve root. It sits attached to the side of the nerve, pushing the normal nerve fibers peripherally over the capsule (it does *not* invade the nerve itself).
*   **Cut Section:** Tan, translucent, and mucoid. May occasionally exhibit cystic changes or areas of degeneration.

#### Microscopic Features
The microscopic architecture is classically biphasic, characterized by alternating zones of variable cellularity:
1.  **Antoni A area (Dense Zone):** 
    *   Compact, densely cellular areas composed of spindle-shaped Schwann cells.
    *   Cells are arranged in interlacing fascicles.
    *   **Verocay bodies:** A highly characteristic feature consisting of palisading (aligned) rows of elongated nuclei separated by anuclear fibrillary processes.
2.  **Antoni B area (Loose Zone):** 
    *   Loosely cellular, hypocellular areas.
    *   Characterized by a myxomatous/mucoid extracellular matrix.
3.  **Degenerative Changes:** Foci of degeneration may contain haemosiderin and lipid-laden macrophages.

> [!warning] Diagram Alert
> A histological drawing showing the biphasic pattern of dense Antoni A areas with nuclear palisading (Verocay bodies) transitioning into loose, myxoid Antoni B areas.

#### Immunohistochemistry (IHC)
*   **[[Tumour Markers|S-100 protein]]:** Strongly and diffusely positive (confirms neural crest/Schwann cell origin).
*   **Epithelial Membrane Antigen (EMA):** Usually negative (helps differentiate from neurofibromas which can sometimes show EMA positivity in perineurial cells).

#### Differential Diagnosis: Schwannoma vs. Neurofibroma

| Feature | Schwannoma (Neurilemmoma) | Neurofibroma |
| :--- | :--- | :--- |
| **Location** | Cerebellopontine angle (CN VIII), extradural sites | Dermis; along major nerve trunks |
| **Number** | Generally solitary (unless syndromic) | Solitary, or multiple in [[Neurofibromatosis type 1]] (NF1) |
| **Genetics** | Bilateral in NF2 (Autosomal dominant, chromosome 22) | Multiple in NF1 (Autosomal dominant, chromosome 17) |
| **Gross Appearance** | Firm, encapsulated, eccentric to nerve, cut surface tan/translucent | Soft, unencapsulated but well-demarcated, cut surface mucoid |
| **Microscopy** | Antoni A area, Antoni B area, Verocay bodies | Dense collagen fibers, abundant extracellular mucoid material, wavy nuclei |
| **Relationship to Nerve** | Encapsulated along the edge of the nerve (does not invade) | Infiltrates and expands the peripheral nerve irregularly |
| **Immunohistochemistry**| S-100 protein strongly positive | EMA positive; sometimes S-100 positive |
| **Biologic Behavior** | Invariably benign | May undergo malignant transformation to Malignant peripheral nerve sheath tumour |

#### Mnemonic for Schwannoma

**SCHWANN**
*   **S** - S-100 protein positive / Sensorineural hearing loss
*   **C** - Cerebellopontine angle / Chromosome 22
*   **H** - Hearing loss
*   **W** - Whorls of cells / Waves of nuclei forming Verocay bodies
*   **A** - Antoni A area & Antoni B area
*   **N** - Neurofibromatosis type 2 (when bilateral)
*   **N** - Non-malignant (Invariably benign)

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
