---
status: pending
tags: []
subject: Pharmacology
topic: Immunosuppressants
up: 1335
---

# Daclizumab

**Drug Class:** Monoclonal antibody, Immunosuppressant, Immunomodulator. 

#### Mechanism of Action
*   **Receptor Inhibition:** Daclizumab acts as an antagonist at the interleukin-2 (IL-2) receptor.
*   **Cellular Target:** It specifically targets proteins expressed on the surface of both [[B lymphocytes]] and [[T lymphocytes]].
*   **Neuroprotection:** By inhibiting the activity and migration of these immune cells, it limits their spread into the brain and spinal cord. This blockade prevents the [[lymphocytes]] from mounting an autoimmune attack against the myelin sheath that surrounds motor nerves.

> [!warning] Diagram Alert
> flowchart showing the mechanism of action of daclizumab blocking the IL-2 receptor on B lymphocytes and T lymphocytes, preventing their migration into the central nervous system and protecting the myelin sheath from degradation

#### Clinical Indications
*   **[[Multiple Sclerosis]] (MS):** Primarily indicated for the management and treatment of multiple sclerosis. 
*   **Therapeutic Positioning:** Due to its significant toxicity profile, daclizumab is typically not used as a first-line agent. It is reserved for patients who have already failed other therapeutic options for MS. 

#### Adverse Effects & Toxicities

| Toxicity Category | Specific Complication | Clinical Implication |
| :--- | :--- | :--- |
| **Infectious** | Serious infections | The drug's potent immunosuppressive nature strongly increases the patient's susceptibility to severe and potentially life-threatening systemic infections. |

#### Mnemonic for Daclizumab
Remember the acronym **DACL**:
*   **D**efends the myelin sheath
*   **A**ntagonizes the IL-2 receptor
*   **C**ontrols migration of B lymphocytes and T lymphocytes into the CNS
*   **L**imited to patients who failed other drugs (due to serious infections)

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
