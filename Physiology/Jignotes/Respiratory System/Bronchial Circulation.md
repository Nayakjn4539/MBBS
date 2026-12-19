---
status: pending
tags: []
subject: Physiology
topic: Respiratory System
up: 526
---
# Bronchial Circulation

The [[lung]] possesses a unique dual blood supply: the [[pulmonary circulation]] and the bronchial circulation. While the pulmonary circulation is dedicated to gas exchange, the bronchial circulation provides systemic arterial blood to nourish the structural and supporting tissues of the respiratory tract.

#### Key Characteristics
*   **Hemodynamics:** It is a high-pressure, low-flow circulation. 
*   **Origin:** Arises directly from the [[thoracic aorta]] or its branches.
*   **Perfusion Pressure:** Supplies blood at a pressure only slightly lower than standard aortic pressure.
*   **Function:** Provides oxygen and nutrients to the lung parenchyma and supporting structures rather than participating in alveolar gas exchange.

> [!warning] Diagram Alert
> Schematic showing the dual blood supply of the lungs, illustrating the branching of the bronchial artery from the thoracic aorta running parallel to the pulmonary artery and airway tree

#### Structures Supplied
The bronchial arteries deliver oxygenated systemic arterial blood to the following structures:
*   [[Trachea]]
*   Bronchial tree (extending down to the level of the terminal bronchioles)
*   Supporting tissues of the lung
*   Adventitia (outer coats) of the pulmonary arteries and pulmonary veins
*   Pleura
*   Hilar lymph nodes

*Mnemonic:* To easily remember the structures nourished by the bronchial circulation, use **BAT PL**:
*   **B**ronchial tree
*   **A**dventitia (of pulmonary vessels)
*   **T**rachea
*   **P**leura
*   **L**ymph nodes (hilar)

#### Venous Drainage and Anastomoses
The drainage of the bronchial circulation is uniquely split, which plays a role in overall circulatory dynamics:
1.  **Systemic Venous Return:** A portion of the capillary beds forms bronchial veins, which drain directly into the azygos vein and eventually return to the right atrium.
2.  **Pulmonary Venous Return:** The remaining portion forms anastomoses with the pulmonary capillaries or pulmonary veins. Because this deoxygenated blood mixes directly with the freshly oxygenated blood in the pulmonary veins heading to the left atrium, it acts as a normal anatomical right-to-left shunt (contributing to venous admixture).

#### Comparison of the Dual Circulations of the Lung

| Feature | Pulmonary Circulation | Bronchial Circulation |
| :--- | :--- | :--- |
| **Primary Function** | Gas exchange | Nourishment of lung parenchyma and airways |
| **Hemodynamic Profile**| Low pressure, high flow | High pressure, low flow |
| **Origin** | Right ventricle $\rightarrow$ Pulmonary artery | Left ventricle $\rightarrow$ Thoracic aorta |
| **Blood Type Carried** | Deoxygenated (in arteries) | Oxygenated (in arteries) |
| **Termination Point** | Ends at the [[alveoli]] | Ends at the terminal bronchioles |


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
