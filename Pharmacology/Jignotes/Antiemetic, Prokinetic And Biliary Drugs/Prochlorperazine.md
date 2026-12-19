---
status: pending
tags: []
subject: Pharmacology
topic: Antiemetic, Prokinetic And Biliary Drugs
up: 799
---

# Prochlorperazine

### **Overview of Prochlorperazine**
Prochlorperazine is a neuroleptic agent belonging to the phenothiazines class of drugs. Within the context of gastrointestinal pharmacology, it is primarily utilized for its potent antiemetic properties rather than its antipsychotic effects. 

### **Mechanism of Action**
*   **Primary Target**: It acts primarily by blocking D2-receptors (dopamine receptors) located in the chemoreceptor trigger zone (CTZ).
*   By inhibiting dopaminergic signaling in the CTZ, it prevents the relay of emetogenic signals to the vomiting center in the brain.

> [!warning] Diagram Alert
> Flowchart illustrating the blockade of D2 receptors in the Chemoreceptor Trigger Zone (CTZ) by prochlorperazine, preventing the transmission of emetic signals to the vomiting center.

### **Therapeutic Indications**
Prochlorperazine is broadly applicable for various emetogenic conditions:
*   **General [[Vomiting]]**: Useful in managing nausea and vomiting due to a wide variety of medical causes.
*   **Cancer Chemotherapy**: Specifically applied for the control of nausea and vomiting induced by antineoplastic agents.
*   **[[Vertigo]]**: Highly effective in treating vertigo that is associated with vomiting episodes.
*   *Important Exception*: It is **not effective** in the treatment or prevention of [[motion sickness]].

### **Dosage and Administration**
The drug is available in multiple formulations to suit different clinical scenarios:
*   **Oral Dose**: Typically 5 to 25 mg.
*   **Intravenous (IV) Dose**: 10 to 20 mg administered as a single dose given slowly over 5 minutes (often used in acute or palliative care settings).
*   **Common Brand Name**: STEMETIL (available as 5 mg and 25 mg tablets, and 12.5 mg/ml injections).

### **Adverse Effects**
Because it crosses the Blood-Brain Barrier and blocks dopamine and other receptors, its adverse effect profile mirrors that of typical antipsychotics:
*   **[[Sedation]]**: A very common side effect due to its central depressant and antihistaminic properties.
*   **Extrapyramidal symptoms (EPS)**: Drug-induced movement disorders (such as acute dystonia, akathisia, or parkinsonism) can occur due to the blockade of central D2-receptors in the basal ganglia. 

---
**Mnemonic to remember Prochlorperazine's clinical profile:**
**"PRO-C-V-V"**
*   **PRO**chlorperazine
*   **C**hemotherapy-induced nausea
*   **V**ertigo
*   **V**omiting (general)
*(Remember: No **M** for Motion sickness!)*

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
