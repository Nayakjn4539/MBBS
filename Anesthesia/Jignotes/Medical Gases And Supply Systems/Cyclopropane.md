---
status: pending
tags: []
subject: Anesthesia
topic: Medical Gases And Supply Systems
up: 40
---

# Cyclopropane

# Cyclopropane in Anesthesia

## Historical Significance and Current Status
Cyclopropane was introduced into clinical practice in 1934 and was historically one of the most popular inhalation anesthetics, rivaling diethyl ether in safety and widespread use. It belongs to the older class of flammable inhalational induction agents. Despite its historical importance, cyclopropane has been completely replaced in modern medical practice by non-flammable, potent fluorinated hydrocarbons like sevoflurane, isoflurane, and desflurane. It is entirely obsolete today primarily due to its highly combustible and explosive nature.

## Physical and Chemical Properties
Understanding the physical nature of cyclopropane is crucial for exams, especially regarding medical gas supply hazards. 

*   **Flammability and Explosion Risk:** Cyclopropane is highly inflammable and explosive. In historical operating theaters, the triad of fire (ignition source, fuel, and oxidizer) took on devastating proportions when this agent was used. 
*   **Operating Theater Precautions:** Because of its explosive capacity, the use of electrocautery was strictly avoided. If cautery absolutely had to be used, it was mandated to be kept at least 25 cm away from the agent to prevent catastrophic operating room fires.

## Storage and Cylinder Specifications
Medical gas storage regulations strictly dictate how cyclopropane is handled and identified in the anesthesia workstation.

*   **Cylinder Color:** It is stored in uniquely identifiable **orange-colored cylinders**.
*   **Physical State:** It is compressed and stored in a **liquid** state.
*   **Cylinder Pressure:** It is maintained at a very low pressure of **75 psi**.
*   **Pin Index Safety System (PISS):** To prevent the accidental attachment of a cyclopropane cylinder to the wrong yoke on the anesthesia machine, the pin index safety system dictates that the pins must align with holes **3 and 6**. 

## Systemic Effects and Pharmacodynamics
While no longer used, the physiological effects of cyclopropane frequently appear in examinations to test understanding of autonomic nervous system interactions with anesthetics.

1.  **Sympathetic Nervous System Stimulation:** Unlike many modern anesthetics that depress the sympathetic nervous system, cyclopropane acts as a strong sympathetic stimulant.
2.  **Myocardial Sensitization:** It heavily sensitizes the myocardium to catecholamines (both endogenous and exogenous). This creates a highly arrhythmogenic environment, meaning patients were at a significant risk for dangerous ventricular arrhythmias.
3.  **Cyclopropane Shock:** This is a classic and highly tested concept. Because cyclopropane artificially elevates and sustains high sympathetic tone during the surgery, an abrupt discontinuation of the gas at the end of the procedure leads to a sudden and massive withdrawal of sympathetic stimulation. This precipitates severe, precipitous hypotension known as *Cyclopropane Shock*.

---

## Easy-to-Remember Mnemonic

To easily recall the most highly tested points about Cyclopropane for your exams, remember the phrase **ORANGE SHOCK**:

*   **O**range cylinder color.
*   **R**eally low pressure (*75 psi*).
*   **A**void Cautery (*Highly explosive and flammable*).
*   **N**erve-racking arrhythmias (*Sensitizes the myocardium to catecholamines*).
*   **G**as stored as a Liquid.
*   **E**mergence causes...
*   **SHOCK** (*Cyclopropane shock due to sudden sympathetic crash upon withdrawal*).

---

## Quick Review Table: Cyclopropane Parameters

Parameter | Essential Details
--- | ---
**Cylinder Color** | Orange <br> *Visual identification prevents mixing with modern gases.*
**Storage Pressure** | 75 psi <br> *A notably low pressure compared to oxygen or air.*
**Physical State** | Liquid <br> *Compresses into a liquid state within the cylinder.*
**Pin Index Position** | 3, 6 <br> *Safety mechanism for the yoke block.*
**Key Complication** | Cyclopropane Shock <br> *Severe hypotension on abrupt withdrawal.*
**Major Hazard** | Highly Explosive <br> *The primary reason it is obsolete today.*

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
