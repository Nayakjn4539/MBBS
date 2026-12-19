---
status: pending
tags: []
subject: Pharmacology
topic: General Anaesthetics
up: 377
---

# Techniques of Inhalational Anaesthetics

**General Delivery Apparatus**
The administration of inhalational anaesthetics is a highly controlled process designed to achieve and maintain the precise depth of anaesthesia safely. 
*   **Components:** Modern administration utilizes sophisticated anaesthetic machines incorporating gas cylinders, specialized graduated vaporizers, flow meters, unidirectional valves, corrugated rubber tubing, and a reservoir bag.
*   **Patient Interface:** The anaesthetic gases are delivered directly to the patient's airway through a tightly fitting [[Oxygen therapy#Face Mask|face mask]], a laryngeal mask, or an endotracheal tube.

> [!warning] Diagram Alert
> diagram showing the components of an anaesthetic machine including vaporizers flow meters and breathing circuits

**Open System**
In an open system, the breathing circuit is designed to allow the patient to inhale a fresh mixture of gases with every breath, while exhalations are completely vented out.
*   **Mechanism:** The exhaled gases are allowed to freely escape through a valve, and a completely fresh anaesthetic mixture is drawn in each time.
*   **Rebreathing:** No rebreathing of the exhaled gases is allowed.
*   **Flow Rates and Consumption:** Because the system constantly requires fresh gas, the flow rates are inherently high, which means significantly more drug is consumed.
*   **Advantages:** The major clinical advantage is precision; predetermined oxygen and anaesthetic concentrations can be accurately delivered to the patient without the dilution effects of rebreathed air.

**Closed (Recirculation) System**
In a closed system (or recirculation system), the patient rebreathes their own exhaled gases after the removal of carbon dioxide, which drastically conserves the anaesthetic agent.
*   **Mechanism:** The system permits a unidirectional flow of gas and the continuous rebreathing of exhaled gases.
*   **Carbon Dioxide Removal:** To prevent dangerous hypercarbia, CO2 absorbers (such as soda lime) are incorporated directly into the anesthesia delivery circuits to chemically scrub carbon dioxide from the exhaled air.
*   **Clinical Cautions and Toxicity Risks:**
    *   **Desiccation Risk:** If the CO2 absorbents become completely desiccated (dried out), substantial quantities of [[carbon monoxide]] can be produced, particularly with the use of the volatile agent [[desflurane]].
    *   **Sevoflurane Interactions:** The interaction of [[sevoflurane]] with desiccated CO2 absorbent can produce a dangerous exothermic reaction leading to airway burns, spontaneous ignition, or fire. Furthermore, the chemical degradation of sevoflurane produces Compound A (pentafluoroisopropenyl fluoromethyl ether), a toxic byproduct associated with transient nephrotoxicity.
    *   **Prevention:** The soda lime used in these circuits must always be fresh and well-hydrated to prevent the formation of these toxic byproducts.

> [!warning] Diagram Alert
> flowchart comparing gas flow in an open system versus a closed recirculation system

**Comparison of Breathing Systems**

| Feature | Open System | Closed System |
| :--- | :--- | :--- |
| **Rebreathing** | None. | Yes, exhaled gases are rebreathed. |
| **Gas Flow Rate** | High. | Low. |
| **Drug Consumption** | High (more drug consumed). | Low (minimizes waste). |
| **Use of CO2 Absorber** | No. | Yes (e.g., soda lime). |
| **Delivery Accuracy** | Highly accurate for predetermined concentrations. | Requires closer monitoring due to rebreathing and gas mixing. |
| **Toxicity Risks** | None from circuit reactions. | Risk of carbon monoxide or Compound A if absorbent is desiccated. |

**Environmental Considerations**
*   **Greenhouse Gases:** Modern inhalation anesthetics are potent greenhouse gases. In systems where gases are vented directly (such as the open system), these gases are typically released from hospital rooftops, contributing to anthropogenic emissions. Recirculation (closed systems) helps minimize this environmental waste.

> **Mnemonic for Closed Circuit Complications**
> To remember the risks associated with desiccated soda lime in closed circuits, use the mnemonic **"SAD Carbon"**:
> *   **S**evoflurane creates...
> *   **A** (Compound A) - leading to renal damage (nephrotoxicity).
> *   **D**esflurane creates...
> *   **Carbon** monoxide!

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
