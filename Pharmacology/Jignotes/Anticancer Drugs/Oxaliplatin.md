---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1253
---

# Oxaliplatin

### **Overview and Classification**
**Oxaliplatin** is a potent antineoplastic agent belonging to the class of **[[platinum coordination complexes]]**. Like other members of its class (e.g., [[cisplatin]], [[carboplatin]]), it functions similarly to [[alkylating agents]] and is considered a cell-cycle nonspecific (CCNS) drug.

### **Chemistry and Structure**
*   It is an **organoplatinum complex**. 
*   Structurally, the central platinum atom is coordinated with **diaminocyclohexane (DACH)** and an **oxalate ligand**. 
*   The oxalate ligand acts as a leaving group during the bioactivation of the drug.

### **Mechanism of Action**
Oxaliplatin exerts its cytotoxic effects by directly targeting and damaging [[DNA]]. 

1. **Nonenzymatic Biotransformation:** Once administered, oxaliplatin undergoes rapid, nonenzymatic conversion to highly reactive derivatives, most notably **Pt(DACH)Cl2 (PtDC)**.
2. **DNA Adduct Formation:** These reactive intermediates bind covalently to DNA, resulting primarily in **intrastrand cross-linking of DNA**. 
3. **Apoptosis:** The formation of these cross-links causes local denaturation of the DNA double helix, inhibiting DNA synthesis and transcription, ultimately leading to [[apoptosis]] (programmed cell death).

> [!warning] Diagram Alert
> mechanism of action of platinum coordination complexes forming intrastrand DNA cross-links

### **Therapeutic Uses**
Oxaliplatin is primarily indicated for the management of advanced gastrointestinal malignancies. It is a cornerstone drug in several widely used combination chemotherapy regimens. 

| Indication | Combination Regimen | Components of the Regimen |
| :--- | :--- | :--- |
| **Metastatic colorectal cancer** | **FOLFOX** | Oxaliplatin + [[5-Fluorouracil]] (5FU) + Leucovorin |
| **[[Colorectal cancer]]** or **Pancreatic cancer** | **FOLFIRINOX** | Oxaliplatin + 5-Fluorouracil (5FU) + Leucovorin + [[Irinotecan]] |
| **[[Gastric cancer]]** | Variable | Used as a core platinum agent in various regimens |

### **Pharmacokinetics (ADME)**
The pharmacokinetic profile of oxaliplatin is dictated by its behavior as an unstable, reactive complex in the plasma.

*   **Administration:** It is administered exclusively via the **intravenous (IV) route**.
*   **Protein Binding:** It binds extensively and **irreversibly** to plasma proteins (approximately 90%).
*   **Metabolism/Biotransformation:** It does not undergo classical hepatic CYP450 metabolism; instead, it relies on nonenzymatic degradation in the plasma.
*   **Elimination Phase:** The elimination of platinum species in the plasma follows a complex **triexponential pattern**. 
    *   The clinically relevant initial half-life ($t_{1/2}$) is very short, approximately **0.32 hours** (range 0.27-0.46).
    *   The slower terminal phases have half-lives of 17 hours and 391 hours, reflecting gradual release from tissue binding sites.
*   **Excretion:** Approximately 54% of the eliminated platinum is recovered in the urine. 

### **Adverse Effects and Toxicity**
While oxaliplatin shares some side effects with other antineoplastic agents, its dose-limiting toxicity is highly specific.

*   **Peripheral Neuropathy**: This is the principal **dose-limiting toxicity** of oxaliplatin. It can present as acute, cold-induced dysesthesias (tingling/pain triggered by cold temperatures) or a chronic, cumulative sensory neuropathy.
*   **Myelosuppression**: Similar to other cytotoxic drugs, it can cause decreases in white blood cells, red blood cells, and platelets.
*   **Gastrointestinal Toxicity**: Includes nausea, vomiting, and diarrhea, though often less emetogenic than cisplatin.

### **Mnemonic for Oxaliplatin**
To remember the key features of Oxaliplatin, use the mnemonic **"OX"**:
*   **O** - **O**rganoplatinum complex / **O**xalate ligand
*   **X** - cross-links (**X**-links) DNA
*   **O** - f**O**lf**O**x & f**O**lfirin**O**x regimens
*   **X** - e**X**treme cold-induced **peripheral neuropathy** (dose-limiting)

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
