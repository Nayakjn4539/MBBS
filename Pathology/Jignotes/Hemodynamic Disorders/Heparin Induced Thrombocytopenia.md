---
status: pending
tags: []
subject: Pathology
topic: Hemodynamic Disorders
up: 78
---

# Heparin Induced Thrombocytopenia

### Heparin-Induced Thrombocytopenia (HIT) Syndrome

**Definition**
Heparin-Induced Thrombocytopenia (HIT) is a serious, potentially life-threatening hemostatic disorder that occurs following the administration of unfractionated heparin. It is paradoxically characterized by [[Drug Induced Thrombocytopenia|thrombocytopenia]] and a high risk of [[thrombosis]]. 

**Pathogenesis**
The underlying mechanism is immune-mediated, involving the formation of autoantibodies against platelet antigens.

*   **PF4 Release:** Normally, Platelet factor 4 (PF4) is stored in the alpha granules of [[platelets]] and is released upon platelet activation.
*   **Neoantigen Formation:** When [[heparin]] is administered, the released PF4 binds to the heparin molecules. This binding causes a conformational change in PF4, creating a neoantigen against which IgG antibodies are formed.
*   **Platelet Activation and Aggregation:** The newly formed PF4-IgG immune complexes attach to and cross-link the Fc receptors on the surface of platelets. This cross-linking leads to robust platelet activation and platelet aggregation.
*   **Amplification Loop:** The activation of platelets causes them to release even more PF4, which binds to more heparin, creating more target antigens and perpetuating the cycle.
*   **Endothelial Activation:** The prothrombotic state is further augmented because HIT antibodies can also bind to heparin-like molecules and PF4-like proteins present on the surface of [[Mechanisms maintining Fluidity of Blood|endothelial cells]], leading to endothelial activation and injury.
*   **Thrombocytopenia:** The binding of HIT antibodies to platelets marks them for destruction. They are subsequently removed from the circulation by splenic macrophages, which directly results in a drop in the platelet count (hence the name of the syndrome).

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of Heparin-Induced Thrombocytopenia, from PF4-heparin binding to the formation of PF4-IgG immune complexes, leading to platelet activation, aggregation, and eventual macrophage clearance.

**Clinical Features and Complications**
While the condition is named for a low platelet count, the most devastating consequence is widespread clotting.
*   **Thrombocytopenia:** This is the most common manifestation.
*   **Thrombosis:** This is the most serious complication, occurring in approximately 50% of cases, and it can affect both veins and arteries.
*   **Sequelae:** Thrombus formation can lead to severe clinical outcomes, including:
    *   [[Cell Death#Necrosis|Necrosis]] of the skin 
    *   [[Gangrene]] of the limbs 
    *   [[Stroke and Rheumatic Heart Disease|Stroke]] 
    *   Myocardial infarction 

**Diagnosis**
*   **Laboratory Testing:** The definitive diagnosis requires the demonstration of anti-PF4-heparin antibodies in the patient's blood.

**Prevention and Management**
*   **Alternative Anticoagulants:** To reduce the risk, low-molecular-weight heparin preparations are preferred, as they induce HIT much less frequently than unfractionated heparin.
*   **Direct Inhibitors:** The risk of HIT can be largely avoided by utilizing other classes of [[anticoagulants]], such as direct inhibitors of factor X and [[Direct Thrombin Inhibitors|thrombin]].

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
