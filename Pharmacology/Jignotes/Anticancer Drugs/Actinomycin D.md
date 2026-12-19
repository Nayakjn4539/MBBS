---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1284
---

# Actinomycin D

### Actinomycin D (Dactinomycin)

Actinomycin D, also known clinically as dactinomycin, is a potent chemotherapeutic agent categorized under antineoplastic agents. It belongs specifically to the class of antitumor antibiotics derived from microbial sources (typically *Streptomyces* species).

#### Classification
*   **Broad Class:** Anticancer Drugs / Cytotoxic Agents
*   **Subclass:** Antitumor Antibiotics

#### Mechanism of Action
The cytotoxic action of Actinomycin D is primarily mediated through its direct structural interaction with cellular genetic material:
1.  **DNA Intercalation:** The drug molecule physically inserts itself (intercalates) directly between the **GC base pairs** (Guanine-Cytosine) of the DNA double helix. 
2.  **Enzyme Blockade:** By wedging itself into the DNA structure, it creates a physical roadblock that prevents the progression of the enzyme [[Inhibitors of RNA Synthesis|RNA polymerase]] along the DNA template.
3.  **Inhibition of Transcription:** Ultimately, Actinomycin D acts by inhibiting **DNA-dependent RNA synthesis**. Without the ability to synthesize RNA, the cancer cell cannot produce essential proteins, triggering [[apoptosis]] (programmed cell death).

> [!warning] Diagram Alert
> Flowchart illustrating Actinomycin D physically intercalating between Guanine-Cytosine (GC) base pairs within a DNA double helix, followed by a blocked RNA polymerase enzyme, resulting in the cessation of DNA-dependent RNA synthesis

#### Pharmacological Summary

| Feature | Description |
| :--- | :--- |
| **Drug Names** | Actinomycin D, Dactinomycin |
| **Drug Class** | Antitumor Antibiotics |
| **Target Binding Site** | DNA double helix, specifically between GC base pairs |
| **Primary Cytotoxic Effect** | Inhibition of DNA-dependent RNA synthesis |

#### Mnemonic
To easily remember the mechanism of action for your exams, use the mnemonic **"ACT"**:
*   **A**ntitumor antibiotic
*   **C**lips tightly to **C**ytosine-Guanine (GC base pairs)
*   **T**erminates **T**ranscription (inhibits DNA-dependent RNA synthesis)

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
