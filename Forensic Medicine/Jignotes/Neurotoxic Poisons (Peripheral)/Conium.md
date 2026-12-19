---
status: pending
tags: []
subject: Forensic Medicine
topic: Neurotoxic Poisons (Peripheral)
up: 228.1
Date: 2026-06-06
Time: 23:20
video link:
---
### **2. CONIUM MACULATUM (SPOTTED HEMLOCK)**

**Source:**
Also known as **Spotted Hemlock** or Poison Hemlock. It grows in wastelands and is often mistaken for parsley or harmless herbs.

**Identification Features:**
*   **Stem:** Smooth, hollow, with **purple spots** (hence "Spotted" Hemlock).
*   **Odour:** The fresh plant smells like **mice** (mousy odour) when crushed.
*   **Root:** Resembles parsnip or sweet potato.

> [!warning] Diagram Alert
> Sketch of Conium maculatum showing purple spots on the stem and parsley-like leaves

**Active Principles:**
*   **Coniine** (the most potent, volatile liquid alkaloid).
*   N-methyl coniine, conhydrine.
*   Found in all parts, but highest concentration in unripe fruits and seeds.

**Mode of Action:**
*   **Peripheral:** Like Curare, it blocks the neuromuscular junction causing flaccid paralysis.
*   **Ganglionic:** Initially stimulates, then depresses autonomic ganglia (Nicotinic effect).

**Clinical Features:**
Symptoms appear within 30 minutes to an hour.
1.  **Neuromuscular:** **Ascending Paralysis** is the hallmark. It starts in the lower limbs (weakness of legs, staggering gait) and ascends to the trunk and upper limbs.
2.  **Sensory:** Numbness and paresthesia may be present.
3.  **Bulbar:** Difficulty in swallowing (dysphagia) and speech (dysarthria) due to paralysis of tongue and pharynx.
4.  **Ocular:** Dilated pupils (**Mydriasis**), ptosis, and diplopia.
5.  **Respiratory:** Death occurs due to respiratory muscle paralysis (asphyxia).
6.  **Mental Status:** The mind remains **clear** until the very end.

**Fatal Dose:** 60 mg of Coniine.
**Fatal Period:** 1 to 3 hours (Few hours).

**Treatment:**
1.  **Decontamination:** Gastric lavage with $KMnO_4$ and activated charcoal.
2.  **Respiratory Support:** Artificial respiration and Oxygen inhalation are life-saving.
3.  **Symptomatic:** Stimulants for cardiac support.

**Autopsy Findings:**
*   General signs of **[[Asphyxia]]**.
*   Specific: Presence of plant parts (leaves/roots) in the stomach.

**Medicolegal Aspects:**
*   **Accidental:** Most common, due to mistaking the plant for edible vegetables like parsley or parsnips.
*   **Historical Execution:** It was the state poison of Ancient Greece; used to execute the philosopher **Socrates** in 399 B.C..

---

### **Comparison of Curare and Conium**

| Feature | **Curare** | **Conium (Hemlock)** |
| :--- | :--- | :--- |
| **Active Agent** | Curarine | Coniine |
| **Source** | *Strychnos toxifera* | *Conium maculatum* |
| **Key ID Feature** | Resinous extract | Purple spots on stem, Mousy odour |
| **Mechanism** | NMJ Blockade (Competitive) | NMJ Blockade + Ganglionic effect |
| **Paralysis Type** | Descending (Face $\rightarrow$ Limbs) | Ascending (Legs $\rightarrow$ Trunk $\rightarrow$ Arms) |
| **Consciousness** | Retained | Retained (Socrates Effect) |
| **Main Use/ML** | Arrow poison, Anesthesia | Accidental poisoning, Execution |

> **Mnemonic for Hemlock (Conium):**
> **SOCRATES**
> **S** - Spots on stem (Purple)
> **O** - Odour (Mousy)
> **C** - Coniine (Alkaloid)
> **R** - Respiratory Failure (Cause of death)
> **A** - Ascending Paralysis
> **T** - Treatment is supportive (Ventilation)
> **E** - Execution (Historical use)
> **S** - Socrates (Famous victim)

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
