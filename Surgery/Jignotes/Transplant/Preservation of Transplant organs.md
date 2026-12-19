---
status: pending
tags: []
subject: Surgery
topic: Transplant
up: 443
---
# Preservation of Transplant Organs

The success of solid organ transplantation relies heavily on the quality of organ preservation during the interval between retrieval from the donor and implantation into the recipient. The primary goal is to maintain organ viability by suppressing metabolism and preventing cellular injury.

### Principles of Organ Preservation

The fundamental physiological principles behind preservation involve three main effects,:
1.  **Hypothermia:** Cooling the organs to <5Â°C suppresses cellular metabolism and reduces tissue oxygen requirements.
2.  **Flushing:** Immediate flushing of the microcirculation prevents [[thrombosis]] and clears the blood.
3.  **Replacement:** The normal extracellular fluid is replaced with a specialized preservation solution designed to minimize cellular swelling and injury.

### Methods of Preservation

There are two primary methods utilised for organ preservation: **Static Cold Storage** and **Machine Perfusion**.

#### 1. Static Cold Storage (SCS)
*   **Mechanism:** This is the traditional and most common method. Organs are flushed in situ with ice-cold preservation solution via cannulae placed in the abdominal aorta and portal vein (for abdominal organs).
*   **Storage:** After removal, the organ is stored in a sterile bag with fresh preservation solution and packed in crushed ice at approximately 4Â°C.
*   **Advantages:** Simple, transportable, and standard for many organs.
*   **Limitation:** Does not allow for functional assessment of the organ during transport.

> [!warning] Diagram Alert
> Illustration showing the packing of a donor kidney in a sterile bag filled with preservation fluid, surrounded by crushed ice in a transport box

#### 2. Machine Perfusion
This technique is increasingly used to improve outcomes, particularly for **Extended Criteria Donors (ECD)** or **Donation after Circulatory Death (DCD)** grafts, .

*   **Hypothermic Machine Perfusion (HMP):** 
    *   The organ is pumped with a cold solution (oxygenated or non-oxygenated).
    *   **Benefit:** Reduces the rate of delayed graft function (DGF) compared to static cold storage.
    *   Often used for kidneys and increasingly for livers.

*   **Normothermic Machine Perfusion (NMP):**
    *   The organ is maintained at physiological temperature (37Â°C) and perfused with a blood-based solution, .
    *   **Key Advantage:** Allows the organ to be metabolically active. This permits **viability testing** and functional assessment before transplantation.
    *   It allows for therapeutic interventions (e.g., defatting a steatotic liver) while on the machine .

*   **Normothermic Regional Perfusion (NRP):**
    *   Used specifically in DCD donors. 
    *   Technique: Extracorporeal membrane oxygenation (ECMO) or bypass is used to recirculate the donor's own oxygenated blood to abdominal organs *in situ* after death but before retrieval.
    *   **Outcome:** Reduces early allograft dysfunction and biliary complications (e.g., ischemic cholangiopathy), .

### Preservation Solutions

Specialized fluids are required to prevent cell swelling and mitigate ischemia-reperfusion injury. The most widely used is the **University of Wisconsin (UW)** solution.

#### University of Wisconsin (UW) Solution
This solution extends cold ischemia time and is the gold standard for the liver, kidney, and pancreas.

| Constituent | Function |
| :--- | :--- |
| **Hydroxyethyl starch (HES)** | Colloid; prevents cellular swelling |
| **Lactobionic acid** | Impermeant; prevents cell swelling |
| **Adenosine** | Precursor for ATP resynthesis |
| **Allopurinol** | Free radical scavenger (xanthine oxidase inhibitor) |
| **Glutathione** | Antioxidant |

**Mnemonic for UW Solution Components:** **GALA-H**
*   **G**lutathione
*   **A**denosine
*   **L**actobionic acid
*   **A**llopurinol
*   **H**ydroxyethyl starch

**Other Solutions:**
*   **Euro-Collins Solution:** An older solution, less commonly used now.
*   **HTK (Histidine-Tryptophan-Ketoglutarate) / Custodiol:** Low viscosity solution often used for kidneys and livers.

### Cold Ischemia Time (CIT)

Cold ischemia time is the duration from the time the organ is cooled and blood supply is stopped until the time it is reperfused in the recipient. Tolerance varies significantly by organ.

| Organ | Safe Maximum Preservation Time (Hours) | Notes |
| :--- | :--- | :--- |
| **Heart** | 4-6 | Least tolerant to ischemia, |
| **Lungs** | 6-8 | |
| **Small Intestine** | 4-6 | Very sensitive to ischemia |
| **Liver** | 10-18 | Typically transplanted within 10-12 hours, |
| **Pancreas** | 10-18 | |
| **Kidney** | 24-36 | Most tolerant to ischemia |

### Organ-Specific Retrieval and Preservation Notes

*   **Kidney:**
    *   Can be flushed *in situ* using a double balloon catheter in the aorta and femoral vein.
    *   Bench surgery is performed to repair vessels or reconstruct multiple renal arteries.
    *   HMP is particularly beneficial for kidneys to reduce delayed graft function.

*   **Liver:**
    *   Flushed via the aorta and portal vein.
    *   Often retrieved *en bloc* with the pancreas and separated on the back table.
    *   Requires meticulous preservation to prevent biliary strictures (ischemic cholangiopathy), especially in DCD grafts .

*   **Pancreas:**
    *   Most frequently damaged organ during retrieval.
    *   Usually retrieved *en bloc* with the liver or spleen.
    *   Preservation is crucial to prevent reperfusion pancreatitis.

*   **Heart:**
    *   Arrested using **cardioplegia solution** infused into the aortic root to stop the heart in diastole and uniformly cool it.
    *   Ischemic time >4 hours is a strong risk factor for mortality.

*   **Lung:**
    *   Bronchial secretions are aspirated and sent for microbiology.
    *   The pleural space is irrigated with antibiotic or aseptic solutions.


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
