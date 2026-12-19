---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1530
---

### **Haldane-Priestley Method**

The **Haldane-Priestley method** is a classical and fundamental clinical technique used in respiratory physiology to obtain a pure sample of alveolar air for the analysis of the partial pressure of oxygen and the partial pressure of carbon dioxide. 

#### **Purpose**
To accurately sample the gases present in the [[alveoli]] without contamination from the [[anatomical dead space]] (the conducting airways where no gas exchange occurs).

#### **Apparatus/Equipment**
*   A long, narrow **Haldane-Priestley tube** (approximately 3 feet in length and 2.5 cm in diameter).
*   A **mouthpiece**.
*   A **side tube** connected to a **sampling tube** or **gas analyzer**.

#### **Procedure**
1.  **Preparation:** The subject breathes normally and places their mouth on the mouthpiece attached to the long tube. 
2.  **Execution:** The subject performs a sudden and maximal **forced expiration** through the tube.
3.  **Sealing:** Immediately at the end of the maximum expiratory effort, the subject actively closes the mouthpiece using their tongue. 
4.  **Collection:** A sample of the air trapped directly next to the mouthpiece is quickly withdrawn via the side tube into the sampling tube.

> [!warning] Diagram Alert
> Illustration of the Haldane-Priestley tube setup demonstrating the long narrow tube, the side sampling port, and the flow of expired air being trapped by the tongue

#### **Physiological Principle**
*   **Washout of Dead Space:** During a forced expiration, the initial volume of air exhaled comes from the conducting airways (the dead space air), which has a gas composition similar to inspired room air.
*   **Collection of Alveolar Gas:** As expiration continues, the dead space air is completely washed out of the respiratory tract. The *last portion* of the air to be forcefully expelled from the depths of the lungs represents true alveolar air. 
*   Because the subject forcefully expires through a 3-foot tube, the dead space air is pushed far down the tube, leaving the pure alveolar air resting right at the mouthpiece where the side sampling port is located.

#### **Comparison with Other Methods**
| Feature | Haldane-Priestley method | Rahn-Otus method |
| :--- | :--- | :--- |
| **Mechanism** | Single forced expiration into a long tube. | Continuous sampling during normal breathing. |
| **Sample Obtained** | Last portion of expelled air. | End-tidal volume sampled via inspiratory/expiratory valves. |
| **Use Case** | Distinct, point-in-time alveolar sample. | Continuous monitoring and automated gas analysis. |

**Mnemonic:** 
To remember the core principle of the Haldane-Priestley method, use **H-P TUBE**:
*   **H**ard expiration (forced)
*   **P**lace tongue to block
*   **T**hree-foot tube
*   **U**ncontaminated sample
*   **B**ottom of the lungs (alveolar air)
*   **E**xtract from the side port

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
