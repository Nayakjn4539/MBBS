---
status: pending
tags: []
subject: Pharmacology
topic: Nsaids
up: 161
---

# Classification of NSAIDs

# Classification of Nonsteroidal Anti-inflammatory Drugs (NSAIDs)

Nonsteroidal anti-inflammatory drugs (NSAIDs) are a class of non-narcotic, non-opioid medications widely used for their analgesic, antipyretic, and anti-inflammatory properties, notably lacking addiction liability. They exert their therapeutic effects primarily by inhibiting the cyclooxygenase ([[Cyclooxygenase Inhibitors|COX]]) enzyme within the [[cyclooxygenase pathway]], thereby preventing prostaglandin synthesis. 

> [!warning] Diagram Alert
> Flowchart showing the arachidonic acid cascade, highlighting the cyclooxygenase pathway and distinguishing the specific sites of action for non-selective COX inhibitors versus selective COX-2 inhibitors

## 1. Classification Based on [[Bicarbonate Buffer#Mechanism of Action|Mechanism of Action]] (COX Selectivity)

The most clinically relevant classification of NSAIDs is based on their relative inhibition of the two main isoforms of the cyclooxygenase enzyme: COX-1 (constitutive) and COX-2 (inducible during inflammation).

### A. [[Non-selective COX Inhibitors]]
These drugs inhibit both COX-1 and COX-2 enzymes. By blocking COX-1, they often lead to classic adverse effects such as gastric ulceration and bleeding.
*   **Examples**: [[Aspirin#Aspirin|Aspirin]], [[Ibuprofen]], Naproxen, [[Diclofenac]], [[Indomethacin]], Phenylbutazone, and [[Piroxicam]].
*   *Note*: Aspirin uniquely forms a covalent interaction with its target, causing irreversible inhibition. It also causes an increase in bleeding time. 

### B. [[Preferential COX-2 Inhibitors]]
These drugs have a higher affinity for COX-2 than COX-1, resulting in effective pain relief and anti-inflammatory action with relatively fewer gastrointestinal side effects compared to older non-selective agents.
*   **Examples**: Meloxicam, Nimesulide.

### C. [[Selective COX-2 Inhibitors]]
These drugs specifically target the COX-2 isoform.
*   **Clinical Use**: Reserved primarily for patients at high risk for gastrointestinal complications.
*   **Adverse Effects**: Clinical trials have shown that selective COX-2 inhibitors carry a significant cardiovascular risk warning, being associated with a roughly 1.4-fold increased incidence of [[Myocardial Infarction)|myocardial infarction]], [[Stroke and Rheumatic Heart Disease|stroke]], and vascular death. Because of this risk, they are contraindicated for perioperative pain in the setting of coronary artery bypass graft (CABG) surgery.
*   **Examples**: [[Celecoxib]], Rofecoxib, and Valdecoxib. *(Note: Rofecoxib and Valdecoxib were ultimately withdrawn due to these cardiovascular risks).*

> **Mnemonic for Selective COX-2 Inhibitors**:
> All selective COX-2 inhibitors end with the suffix **-COXIB**. 
> (*"**C**atch **O**ur **X**-tra **I**nflammatory **B**lockers"* = **Celecoxib**, **Rofecoxib**, **Valdecoxib**)

### D. Analgesic-Antipyretics with Poor Anti-inflammatory Action
Often grouped with NSAIDs in clinical practice, these drugs provide pain and fever relief but have minimal effect on peripheral inflammation.
*   **Examples**: [[Paracetamol]] (also known as [[Acetaminophen]]).

---

## 2. Classification Based on Chemical Structure

Understanding the chemical origin of these drugs helps in predicting cross-allergies and specific toxicities (such as analgesic nephropathy). 

| Chemical Class | Key Examples |
| :--- | :--- |
| **Salicylic Acid Derivatives** | Aspirin (Acetyl salicylic acid) |
| **Propionic Acid Derivatives** | Ibuprofen, Naproxen, Ketoprofen |
| **Acetic Acid Derivatives** | Indomethacin, Diclofenac, Ketorolac, Sulindac |
| **[[Enolic Acid Derivatives]]** (Oxicams) | Piroxicam, Meloxicam |
| **Anthranilic Acid Derivatives** (Fenamates) | Mefenamic acid |
| **[[Pyrazolone Derivatives]]** | Phenylbutazone, Oxyphenbutazone |
| **Para-aminophenol Derivatives** | Paracetamol (Acetaminophen) |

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
