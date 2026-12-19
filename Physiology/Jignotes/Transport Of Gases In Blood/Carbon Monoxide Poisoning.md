---
status: pending
tags: []
subject: Physiology
topic: Transport Of Gases In Blood
up: 555
---

# Carbon Monoxide Poisoning

### **Pathophysiology of Carbon Monoxide Poisoning**

[[Carbon monoxide]] (CO) is a highly toxic, odorless, and colorless gas produced by the incomplete combustion of carbon-containing materials (e.g., car exhaust, malfunctioning heaters, smoke from fires). It exerts its lethal effects primarily by disrupting the transport of oxygen in the blood, leading to severe tissue hypoxia.

#### **1. High Affinity for Hemoglobin**
*   **Binding Site:** CO binds to the exact same heme group on the [[hemoglobin]] molecule as oxygen ($O_2$).
*   **Affinity:** The binding affinity of hemoglobin for CO is approximately **200 to 210 times greater** than its affinity for $O_2$. 
*   **Formation of COHb:** Even minimal concentrations of CO in inspired air can displace $O_2$ and rapidly form **carboxyhemoglobin (COHb)**. 

#### **2. Classification as [[Anemic Hypoxia]]**
*   Carbon monoxide poisoning is classically categorized as a form of **anemic hypoxia**.
*   In this state, the **arterial partial pressure of oxygen ($PaO_2$)** remains entirely *normal* because the amount of $O_2$ dissolved in the [[Blood|blood plasma]] is unaffected. 
*   However, the actual **oxygen-carrying capacity** of the blood is drastically reduced because the functional hemoglobin available to bind $O_2$ is depleted.

#### **3. Leftward Shift of the Oxyhemoglobin Dissociation Curve**
*   The presence of CO bound to one or more of the four heme sites alters the conformational state of the hemoglobin molecule.
*   This allosteric change dramatically **increases the affinity** of the remaining unbound heme sites for $O_2$.
*   As a result, the oxyhemoglobin dissociation curve **shifts to the left**, meaning that hemoglobin holds onto $O_2$ much more tightly and fails to unload it efficiently at the tissue capillaries. 
*   *Conclusion:* The patient suffers a double insultâ€”less total $O_2$ is carried, and the $O_2$ that *is* carried is not properly released to the tissues.

> [!warning] Diagram Alert
> A graph showing the normal Oxyhemoglobin Dissociation Curve compared to the curve during Carbon Monoxide poisoning, demonstrating both a severely depressed maximum oxygen content (lowered plateau) and a prominent leftward shift.

---

### **Clinical Manifestations**

*   **Cherry-Red Discoloration:** Unlike classic hypoxia which produces bluish [[Cyanosis in newborn|cyanosis]], COHb has a distinctive **bright cherry-red color**. This coloration is visible in the skin, nail beds, and mucous membranes, often masking the underlying hypoxia and giving the patient a deceptively "healthy" appearance.
*   **Absence of Respiratory Drive:** Because the arterial PO2 remains normal, the [[peripheral chemoreceptors]] (located in the carotid bodies and aortic bodies) are *not* stimulated. Therefore, patients typically do *not* exhibit hyperventilation or [[Common Respiratory symptoms#Dyspnea|dyspnea]] (air hunger).
*   **Neurological Symptoms:** The brain is highly sensitive to hypoxia. Progressive accumulation of COHb leads to headache, nausea, dizziness, confusion, impaired judgment, and motor incoordination. 
*   **Severe Toxicity:** When 70% to 80% of circulating hemoglobin is converted to carboxyhemoglobin, it culminates in [[coma]], convulsions, and death. Chronic sublethal exposure can lead to progressive brain damage and a parkinsonism-like state.

---

### **Diagnostic Pitfalls: Pulse Oximetry**

Standard pulse oximeters measure oxygen saturation ($SpO_2$) by differentiating the light absorption of oxyhemoglobin and deoxyhemoglobin. 
*   **The Fallacy:** Standard oximeters cannot distinguish between oxyhemoglobin and carboxyhemoglobin. 
*   **The Result:** A patient with severe carbon monoxide poisoning will falsely display a normal or near 100% $SpO_2$ reading.
*   **The Solution:** Accurate diagnosis requires a **carbon monoxide oximeter (co-oximeter)** or a direct [[Etiology and management of respiratory acidosis|arterial blood gas]] (ABG) analysis measuring COHb levels.

---

### **Key Blood Parameters in Carbon Monoxide Poisoning**

| Parameter | Value in CO Poisoning | Rationale |
| :--- | :--- | :--- |
| **Arterial PO2 ($PaO_2$)** | **Normal** | Dissolved $O_2$ in plasma is unaffected by CO binding to Hb. |
| **Oxygen Saturation ($SaO_2$)** | **Decreased** | Functional Hb sites are occupied by CO (though standard pulse oximetry falsely reads normal). |
| **Total Oxygen Content** | **Severely Decreased** | Total carrying capacity is crippled due to lack of available heme groups. |
| **Arterial PCO2 ($PaCO_2$)** | **Normal** | Ventilation is generally not stimulated; $CO_2$ elimination remains normal. |

---

### **Management and Treatment**

The primary goal of therapy is to rapidly detach CO from hemoglobin and restore tissue oxygenation.

1. **Administration of 100% Oxygen:**
   *   Breathing 100% $O_2$ greatly increases the alveolar PO2, which helps directly compete with and displace CO from the hemoglobin binding sites.
2. **Hyperbaric Oxygen Therapy (HBOT):**
   *   Administering 100% $O_2$ at 2 to 3 atmospheres of pressure inside a barometric chamber.
   *   *Mechanism:* Increases the amount of freely **dissolved oxygen** in the blood plasma to levels that can sustain tissue life independent of hemoglobin (up to 6 mL $O_2$ / dL blood). It also massively accelerates the dissociation of COHb.
3. **Addition of 5% Carbon Dioxide:**
   *   Historically or occasionally, 5% $CO_2$ is added to the inspired $O_2$ mixture to aggressively stimulate the respiratory center in the medulla, thereby increasing [[alveolar ventilation]] and accelerating the washout of CO.

---

### **Mnemonic for Carbon Monoxide Poisoning**

To remember the key physiological features of CO poisoning, remember **C-O-M-A**:
*   **C** - **Carboxyhemoglobin** formation (210x higher affinity than oxygen)
*   **O** - **[[Oxygen dissociation curve]]** shifts to the **LEFT** (oxygen is trapped on Hb)
*   **M** - **Masked hypoxia** (cherry-red skin, normal PO2, fake normal pulse ox)
*   **A** - **Anemic hypoxia** classification (reduced functional hemoglobin capacity)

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
