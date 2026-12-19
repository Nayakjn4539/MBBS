---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1281
---

# Topotecan

*Note: While the provided sources identify Topotecan as a topoisomerase inhibitor that interacts with membrane transporters, the detailed mechanisms of action, specific clinical indications, and expanded pharmacokinetic profiles provided below are not from the provided sources. You may want to independently verify that information.*

### **Overview and Classification**
*   **Drug Class:** Camptothecin derivative
*   **Target Category:** Topoisomerase I inhibitor
*   **Cell-Cycle Specificity:** S-phase specific (targets actively replicating [[DNA]])

### **Mechanism of Action**
*   **Normal Function:** The enzyme Topoisomerase I normally relieves torsional strain (supercoiling) ahead of the replication fork by inducing reversible, single-strand DNA breaks.
*   **Drug Action:** Topotecan binds to the topoisomerase I-DNA cleavable complex.
*   **Inhibition of Re-ligation:** The drug stabilizes this complex and prevents the re-ligation of the cleaved DNA strand.
*   **Lethal DNA Damage:** When the advancing replication fork collides with this stabilized complex during the [[Cell Cycle|S phase]], the single-strand break is converted into an irreversible double-strand DNA break. This catastrophic damage ultimately triggers cellular apoptosis.

> [!warning] Diagram Alert
> Flowchart demonstrating the replication fork colliding with the Topotecan-stabilized Topoisomerase I-DNA complex leading to double-strand DNA breaks and apoptosis

### **Clinical Indications**
Topotecan is primarily utilized as a second-line or salvage therapy for specific solid tumors:
*   **[[Ovarian cancer]]**: Used for metastatic disease after failure of initial or subsequent [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]] regimens (e.g., platinum- or taxane-based agents).
*   **Small cell lung cancer**: Indicated for platinum-sensitive disease after failure of first-line chemotherapy.
*   **[[Carcinoma of Cervix|Cervical cancer]]**: Used in combination with [[cisplatin]] for late-stage, recurrent, or metastatic disease.

### **Pharmacokinetics and Membrane Transporters**
*   **Excretion:** Topotecan undergoes significant [[Excretion of Drugs#Renal Excretion|renal excretion]]. Careful dose adjustments are strictly required for patients with renal impairment to avoid severe toxicity. 
*   **Membrane Transporters:** Topotecan interacts significantly with membrane transporters. Specifically, it is a known substrate for efflux pumps like P-glycoprotein and breast cancer resistance protein, which can directly mediate [[drug resistance]] and restrict the drug's distribution into certain tissues.

### **Adverse Effects**
| System | Specific Adverse Effects | Clinical Notes |
| :--- | :--- | :--- |
| **Hematologic** | Myelosuppression, [[Neutropenia]], Thrombocytopenia, [[Definition and Classification of Anemia\|Anemia]] | This is the most common and **dose-limiting toxicity**. Regular complete blood count monitoring is mandatory during treatment. |
| **Gastrointestinal** | Nausea, [[Vomiting]], [[Acute Diarrhoeal Diseases\|Diarrhea]] | Frequently observed; can be managed with standard prophylactic antiemetic agents. |
| **Dermatologic** | [[Alopecia Areata\|Alopecia]] | Reversible, total body hair loss is common. |
| **Constitutional** | Asthenia, Fatigue | Highly prevalent during active treatment cycles. |

### **Mnemonic for Topotecan**
Remember the acronym **TOPO**:
*   **T** - **T**opoisomerase I inhibitor
*   **O** - **O**varian cancer & **O**ther solid tumors (like small cell lung cancer)
*   **P** - **P**ancytopenia (severe myelosuppression)
*   **O** - **O**ut via kidneys (requires dose adjustment in renal impairment)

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
