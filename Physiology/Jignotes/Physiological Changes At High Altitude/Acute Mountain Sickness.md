---
status: pending
tags: []
subject: Physiology
topic: Physiological Changes At High Altitude
up: 570
---

# Acute Mountain Sickness

### Acute Mountain Sickness (AMS)

Acute Mountain Sickness is a syndrome that occurs in a small percentage of individuals (lowlanders) who ascend rapidly to high altitudes without allowing adequate time for acclimatization. The condition is triggered by severe [[hypoxia]] due to a drop in alveolar PO2 associated with reduced barometric pressure. 

#### Onset and Duration
*   **Onset:** Symptoms typically begin within **4 to 24 hours** (up to 2 days) after rapid ascent.
*   **Duration:** Normally lasts **4 to 8 days** before the body begins to compensate, provided the condition does not progress to severe complications. 

#### Clinical Features
The rapid onset of hypoxia leads to a constellation of symptoms affecting multiple systems. 

*   **Neurological:** Headache, loss of coordination, impaired judgment, memory loss, irritability, and sometimes euphoria and emotional changes. 
*   **Gastrointestinal:** Nausea, vomiting, and [[Epidemiology & control of acute diarrheal disease|diarrhea]]. 
*   **Cardiopulmonary:** [[Common Respiratory symptoms#Dyspnea|Dyspnea]] (shortness of breath), breathlessness, and palpitations.
*   **General:** Severe fatigue and insomnia. 

> **Mnemonic:** To remember the core symptoms of AMS, think of the word **HIND**
> **H**eadache
> **I**nsomnia
> **N**ausea (and vomiting/diarrhea)
> **D**yspnea (and fatigue)

---

### Severe Complications of Acute Mountain Sickness

If unresolved, AMS can rapidly progress to two life-threatening conditions involving severe fluid shifts: High-Altitude Cerebral Edema (HACE) and High-Altitude Pulmonary Edema (HAPE).

> [!warning] Diagram Alert
> flowchart showing the pathophysiological mechanisms of high altitude cerebral edema and high altitude pulmonary edema

#### 1. High-Altitude Cerebral Edema (HACE)
Severe hypoxia causes profound dysregulation in the [[cerebral circulation]], leading to an accumulation of fluid in the brain tissue.

*   **Pathophysiology:**
    1.  **Hemodynamic mechanism:** Hypoxia causes local vasodilation of cerebral blood vessels. This dilation increases blood flow into the capillaries, raising capillary pressure and forcing fluid to leak into cerebral tissues. 
    2.  **Chemical mechanism:** Factors such as vascular endothelial growth factor (VEGF) and inflammatory cytokines are released, which increase endothelial cell permeability and exacerbate the [[edema]].
*   **Clinical Presentation:** Severe disorientation, lethargy, cognitive decline, and ultimately [[coma]] if untreated.

#### 2. High-Altitude Pulmonary Edema (HAPE)
Hypoxia induces a strong, but uneven, constriction of the pulmonary vasculature, which overwhelms the pulmonary capillaries.

*   **Pathophysiology:**
    1.  Severe hypoxia causes pulmonary arterioles to constrict powerfully (hypoxic pulmonary vasoconstriction). 
    2.  Because the constriction is uneven, the entire [[cardiac output]] is forced through a reduced number of unconstricted pulmonary vessels.
    3.  This dramatically elevates pulmonary capillary hydrostatic pressure in those isolated areas.
    4.  Fluid leaks into the [[alveoli]], causing localized edema that rapidly spreads, further compromising gas exchange. 
*   **Clinical Presentation:** Severe dyspnea, cough, and the production of **pink frothy sputum**.

### Comparison of HACE and HAPE

| Feature | High-Altitude Cerebral Edema | High-Altitude Pulmonary Edema |
| :--- | :--- | :--- |
| **Primary Target** | Brain tissue | Lungs / Alveoli |
| **Vascular Response to Hypoxia** | Vasodilation | Vasoconstriction (uneven) |
| **Key Mediators** | Increased cerebral capillary pressure, vascular endothelial growth factor, inflammatory cytokines | Increased pulmonary capillary hydrostatic pressure, sympathetic activity |
| **Hallmark Symptoms** | Severe disorientation, loss of coordination, coma | Dyspnea, cough, pink frothy sputum |

---

### Management and Treatment

The management of Acute Mountain Sickness and its complications revolves around rapidly restoring tissue oxygenation and controlling fluid shifts.

1.  **Immediate Descent:** The definitive and most important treatment for all forms of high-altitude illness is an immediate descent to a lower altitude.
2.  **[[Oxygen Therapy]]:** Prompt administration of 100% oxygen can reverse the pathophysiological processes (especially [[Hemodynamic Pulmonary Edema|pulmonary edema]]) within hours. 
3.  **Hyperbaric Chamber:** If descent is impossible, placing the patient in a portable hyperbaric chamber simulates a lower altitude by increasing ambient pressure.
4.  **Pharmacotherapy:**
    *   ***[[Acetazolamide]]:*** A diuretic that acts as a carbonic anhydrase inhibitor. It stimulates respiration, increases arterial PCO2, and reduces the formation of [[cerebrospinal fluid]], providing benefit in acute mountain sickness.
    *   ***[[Glucocorticoids]]:*** High doses of steroids (such as [[dexamethasone]]) are often administered, particularly when [[cerebral edema]] is marked, to reduce inflammation and capillary permeability.
    *   ***Nifedipine:*** A calcium channel blocker that promotes vasodilation. It is highly effective in lowering pulmonary artery pressure and is a mainstay in the treatment of High-Altitude Pulmonary Edema.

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
