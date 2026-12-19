---
status: pending
tags: []
subject: Pharmacology
topic: Sulfonamides, Cotrimoxazole And Quinolone
up: 936
---

# Balofloxacin

### **Overview of Balofloxacin**
Balofloxacin is a fluoroquinolone (FQ) antibiotic developed in Korea in the 1990s. It is currently marketed in India and a select few other countries, but it is **not** available or approved for use in Europe or the USA. It demonstrates potent bactericidal activity and is utilized for various respiratory and urinary infections.

### **Mechanism of Action**
Like other drugs in the fluoroquinolone class, Balofloxacin exerts its bactericidal action by targeting essential bacterial enzymes:
*   It actively inhibits bacterial DNA gyrase, an enzyme crucial for the supercoiling, replication, and transcription of bacterial DNA.

> [!warning] Diagram Alert
> flowchart showing the mechanism of action of fluoroquinolones inhibiting bacterial DNA gyrase and topoisomerase IV leading to bacterial cell death

### **Antimicrobial Spectrum**
Balofloxacin exhibits a broad spectrum of activity against both Gram-positive bacteria and Gram-negative bacteria. Its highly notable coverage includes:
*   *Streptococcus pneumoniae*
*   *Methicillin-resistant Staphylococcus aureus* ([[Staphylococcal infections|MRSA]])

### **Pharmacokinetics**
The pharmacokinetic profile of Balofloxacin makes it suitable for systemic use:

| Pharmacokinetic Parameter | Characteristics |
| :--- | :--- |
| **Absorption** | Well absorbed via the oral route. |
| **Metabolism** | Undergoes very little hepatic metabolism. |
| **Excretion** | Predominantly excreted unchanged in the urine. |
| **Half-life (t½)** | Approximately 7–8 hours. |

### **Clinical Indications**
Although limited data are available regarding its long-term widespread efficacy and safety, Balofloxacin is indicated for the treatment of several infectious conditions:
1.  Sinusitis
2.  Acute exacerbations of [[chronic bronchitis]]
3.  Community-acquired pneumonia 
4.  Urinary tract infection (UTI)

> **Mnemonic for Indications:** **"CUPS"**
> *   **C**hronic bronchitis (exacerbations)
> *   **U**rinary tract infection
> *   **P**neumonia (Community-acquired)
> *   **S**inusitis

### **Adverse Effects**
Balofloxacin shares an adverse effect profile similar to other [[Fluroquinolones|fluoroquinolones]]. Important adverse reactions include:
*   **Gastrointestinal:** Nausea, loss of appetite.
*   **Central Nervous System:** Dizziness, [[Inherited Peripheral Neuropathy|peripheral neuropathy]].
*   **Dermatological:** Skin rashes, photosensitivity reactions.
*   *Note on Cardiac Toxicity:* Its potential to cause QTc prolongation remains unknown due to limited clinical data.

> **Mnemonic for Adverse Effects:** **"P-NADS"**
> *   **P**hotosensitivity / **P**eripheral neuropathy
> *   **N**ausea
> *   **A**ppetite loss
> *   **D**izziness
> *   **S**kin rashes

### **Dosage and Administration**
*   **Standard Dose:** 100–200 mg administered BD (twice daily).
*   **Common Trade Names (Brands):** BALOSTAR, BALOWIN, B-CIN.
*   **Formulations:** Available as 100 mg tablets.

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
