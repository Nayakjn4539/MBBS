---
status: pending
tags: []
subject: Pathology
topic: Red Blood Cell And Bleeding Disorders
up: 507
---

# Glanzmann Thrombasthenia

### Definition
Glanzmann thrombasthenia is a rare, hereditary, qualitative platelet disorder that is primarily characterized by a profound defect in [[Platelets|platelet aggregation]]. 

### Pathogenesis
The formation of a stable blood clot requires proper functioning of the primary hemostasis pathway.
*   **Normal Physiology:** During normal platelet aggregation, [[fibrinogen]] acts as a vital bridge by binding to specialized surface receptors on adjacent platelets known as glycoprotein IIb-IIIa (Gp IIb-IIIa).
*   **Pathological Defect:** In Glanzmann thrombasthenia, there is a genetic deficiency or severe dysfunction of the Gp IIb-IIIa receptor complex. 
*   **Consequence:** Due to the missing or defective receptors, fibrinogen cannot cross-link the platelets, leading to a complete failure of platelet aggregation and an inability to form an effective hemostatic plug.

> [!warning] Diagram Alert
> flowchart showing normal platelet aggregation with fibrinogen bridging Gp IIb-IIIa receptors compared to the failure of this bridging mechanism in Glanzmann thrombasthenia

### Clinical Features
Because the coagulation cascade factors are perfectly intact and the defect is isolated to the platelets, the bleeding pattern is characteristically mucocutaneous (surface bleeding). 
Common clinical manifestations include:
*   **Petechiae** and **[[Hemorrhagic Disorders|purpura]]** (pinpoint to slightly larger skin hemorrhages).
*   **Mucosal bleeds** such as recurrent [[Vitamin K|epistaxis]] (nosebleeds) and gingival bleeding.
*   **Prolonged bleeding** following minor trauma, tooth extractions, or surgical procedures.

### Laboratory Diagnosis
The diagnosis hinges on distinguishing this condition from quantitative platelet disorders (like thrombocytopenia) and coagulation factor deficiencies (like hemophilia) through specific hematological panels.

| Investigation / Parameter | Finding in Glanzmann Thrombasthenia |
| :--- | :--- |
| **Platelet count** | Normal |
| **Bleeding time** (BT) | Increased (Prolonged) |
| **Prothrombin time** (PT) | Normal |
| **Activated partial thromboplastin time** (APTT) | Normal |
| **Platelet aggregation studies** | Abnormal (fails to aggregate with [[Adenosine Diphosphate\|ADP]]) |
| **Clot retraction test** | Absent or markedly reduced |

> **Mnemonic to Remember the Defect:**
> **G**lanzmann has no **G**lue! 
> **G**lanzmann lacks the **G**lycoprotein IIb/IIIa (**G**p IIb-IIIa) receptor, which is the necessary "**G**lue" (binding to fibrinogen) for platelets to stick together.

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
