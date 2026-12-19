---
status: pending
tags: []
subject: Pharmacology
topic: Antiemetic, Prokinetic And Biliary Drugs
up: 820
---

# Benzodiazepines

### **Overview and Mechanism of Action**
*   Benzodiazepines possess weak antiemetic properties.
*   Their antiemetic efficacy is primarily based on their **sedative action** and anxiolytic effects, rather than a direct antagonism of neurotransmitters at the vomiting center or the chemoreceptor trigger zone (CTZ).

### **Clinical Indications in Antiemesis**
*   **Adjuvant Therapy**: They are rarely used as standalone antiemetics. Instead, they are administered before [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]] as an **adjuvant** to primary antiemetics, such as [[metoclopramide]] or [[ondansetron]].
*   **Anticipatory Vomiting**: They are highly effective in relieving the psychogenic component of nausea and preventing anticipatory vomiting (nausea and vomiting triggered by the anxiety, memory, or expectation of chemotherapy).
*   **Amnesia**: They produce [[anterograde amnesia]] for the unpleasant procedure, which improves overall patient tolerance and compliance during subsequent chemotherapy cycles.

> [!warning] Diagram Alert
> Flowchart showing the role of Benzodiazepines as adjuvants in chemotherapy (reducing anxiety, preventing anticipatory vomiting, causing amnesia, and suppressing dystonia)

### **Additional Benefits**
*   **Suppression of Extrapyramidal Side Effects**: Benzodiazepines are highly useful in suppressing the dystonic side effects commonly associated with the use of metoclopramide and other neuroleptic antiemetics.

### **Preferred Agents and Administration**
*   **Lorazepam**: Can be administered orally or intravenously. A typical dosing schedule in specific protocols (e.g., palliative care or advanced disease) is *0.5–2.0 mg IV every 4–6 hours*, or *0.5–1.0 mg p.o. every 4–6 hours*.
*   **[[Anticonvulsants|Diazepam]]**: Administered orally or intravenously prior to the emetogenic procedure.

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
