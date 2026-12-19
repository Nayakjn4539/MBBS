---
status: pending
tags: []
subject: Pharmacology
topic: Antiviral Drugs
up: 1094
---

# Letermovir

### Letermovir (Prevymis)

**Letermovir** (also known experimentally as **AIC246**) is a novel anticytomegalovirus compound developed to combat specific viral infections. 

#### Mechanism of Action
*   **Target:** The drug specifically targets the viral terminase complex.
*   **Action:** By interfering with the viral terminase, Letermovir successfully inhibits human cytomegalovirus ([[Cytomegalovirus#Cytomegalovirus|Cytomegalovirus]]) replication through a highly specific antiviral mechanism. 

> [!warning] Diagram Alert
> Flowchart demonstrating the replication cycle of human cytomegalovirus highlighting the viral terminase enzyme complex as the specific target for Letermovir

#### Regulatory and Clinical Status
*   **Approval:** The drug received prescribing information highlights from the FDA in 2017 under the brand name **Prevymis**.
*   **Utility:** Primarily utilized as a targeted therapy against human cytomegalovirus due to its unique mechanism that sets it apart from traditional DNA polymerase inhibitors.

#### Key Characteristics Summary

| Feature | Description |
| :--- | :--- |
| **Generic Name** | Letermovir |
| **Brand Name** | Prevymis |
| **Investigational Name** | AIC246 |
| **Target Organism** | Human cytomegalovirus (CMV) |
| **Mechanism / Target** | Inhibits viral terminase |

#### Mnemonic for Exams
To easily remember the mechanism of action for this drug:
*   ***Let*ermovir *Term*inates the virus!** $\rightarrow$ **Let**ermovir inhibits viral **Term**inase to stop CMV.

*Note: The provided sources highlight the molecular target, general mechanism, and FDA documentation year for Letermovir. Detailed pharmacokinetics, clinical dosing regimens, and adverse effect profiles are not contained within the given sources and would require independent verification.*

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
