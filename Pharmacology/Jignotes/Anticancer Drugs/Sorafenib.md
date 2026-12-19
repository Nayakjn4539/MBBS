---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1310
---

# Sorafenib

**Overview and Drug Class**
Sorafenib is a targeted antineoplastic drug classified primarily as an [[angiogenesis inhibitor]] and a tyrosine kinase inhibitor. By disrupting the blood supply that tumors rely on for growth and metastasis, it effectively starves the cancer cells.

**Mechanism of Action**
*   **Target:** Sorafenib primarily acts as a VEGF inhibitor (vascular endothelium growth factor inhibitor). 
*   **Action:** It binds to and blocks the VEGF receptor and other intracellular kinases involved in the signaling cascades that regulate cancer cell proliferation and aberrant tumor angiogenesis. 

> [!warning] Diagram Alert
> flowchart showing Sorafenib blocking the VEGF receptor on endothelial cells, leading to halted angiogenesis and subsequent tumor starvation

**Therapeutic Uses**
Sorafenib is clinically indicated for specific solid tumors, primarily:
*   **[[Hepatocellular carcinoma]]**: It is a prominent first-line treatment and the drug of choice for advanced liver cancers.
*   **Renal cell cancer**: Used in the management of advanced kidney cancers.

**Pharmacokinetics**
The pharmacokinetic profile of Sorafenib is unique due to its absorption and metabolic pathways:
*   **Absorption:** The absolute oral bioavailability of Sorafenib is unknown. A significant fraction of the oral dose is recovered in the feces as unchanged drug, which suggests either poor intestinal absorption or significant biliary excretion. Time to peak plasma concentration (Tmax) is approximately 3 hours.
*   **Distribution:** It is highly bound to plasma proteins (99.5%). The apparent volume of distribution is calculated at 3.19 L/kg.
*   **Metabolism:** Sorafenib is extensively metabolized in the liver. It is cleared by both **CYP3A4**-dependent and **UGT1A9**-dependent metabolism. 
*   **Elimination and Half-Life:** The systemic clearance is approximately 1.31 mL/min/kg, with a relatively long elimination half-life of 25.6 hours.
*   **Dosing:** In cancer patients, it is typically given as a 400-mg oral dose twice daily to maintain steady-state peak concentrations (around 7.7 µg/mL).

**Mnemonic for Sorafenib**
To remember the primary indications and mechanism of Sorafenib, use the mnemonic **"SO-RA-VEGF"**:
*   **SO**lid tumors
*   **R**enal cell cancer
*   **A**dvanced Hepatocellular carcinoma
*   **VEGF** inhibitor (blocks angiogenesis)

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
