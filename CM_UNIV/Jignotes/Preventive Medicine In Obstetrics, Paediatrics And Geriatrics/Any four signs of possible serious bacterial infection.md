---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 356
---

# Any four signs of possible serious bacterial infection

### **Signs of Possible Serious Bacterial Infection (PSBI) in a Sick Young Infant**

According to the *Integrated Management of Neonatal and Childhood Illness (IMNCI)* guidelines, a sick young infant (age up to 2 months) must be rapidly assessed for signs of very severe disease or possible serious bacterial infection (PSBI). 

Here are the critical danger signs. *Note: Although the question asks for four, it is vital to know all the major signs for exam purposes.*

1. **<u>Poor Feeding or Inability to Feed</u>:** The infant has stopped feeding well or is completely unable to suckle at the breast. 
2. **<u>Convulsions (Fits)</u>:** Any history of recent convulsions or actively convulsing at the time of presentation. 
3. **<u>Fast Breathing</u>:** A respiratory rate of **60 breaths per minute or more**. *(Must be counted for one full minute while the infant is calm; if high, the count must be repeated to confirm as young infant breathing is often erratic)*.
4. **<u>Severe Chest Indrawing</u>:** Deep inward movement of the lower chest wall during inspiration. 
5. **<u>Temperature Abnormalities</u>:** 
   * **Fever:** Axillary temperature of **37.5°C or above**.
   * **Hypothermia:** Low body temperature of **less than 35.5°C**.
6. **<u>Lethargy or Unconsciousness</u>:** The infant exhibits movement *only* when stimulated, or there is *no movement at all*.

---

### **Mnemonic to Remember PSBI Signs**

> 💡 **Funny Mnemonic: "<u>F</u>at <u>C</u>ats <u>F</u>ind <u>M</u>ice <u>S</u>o <u>T</u>asty"**
> * **<u>F</u>**eeding poorly
> * **<u>C</u>**onvulsions
> * **<u>F</u>**ast breathing (≥ 60/min)
> * **<u>M</u>**ovement only on stimulation (Lethargic)
> * **<u>S</u>**evere chest indrawing
> * **<u>T</u>**emperature abnormal (Fever ≥37.5°C or Hypothermia <35.5°C)

---

### **Clinical Relevance & Triage**

In the IMNCI color-coded triage system, the presence of **even a single sign** from the above list classifies the young infant into the **<span style="color:red">PINK Category (Very Severe Disease)</span>**. 

* **Clinical Action:** These infants require *urgent attention* and cannot be managed at the primary level. They are at immediate risk of fatality.
* **Immediate Protocol:** 
  1. Give the **first dose of appropriate intramuscular antibiotics** (e.g., Ampicillin and Gentamicin).
  2. Treat to prevent low blood sugar.
  3. Keep the young infant strictly warm (prevent hypothermia).
  4. **Refer URGENTLY** to a higher medical facility/hospital.

---

### **IMNCI Triage Classification Table for PSBI**

| **Signs Assessed** | **IMNCI Color Code** | **Classification** | **Action / Treatment Identified** |
| :--- | :---: | :--- | :--- |
| • Not feeding well <br> • Convulsions <br> • Fast breathing (≥ 60/min) <br> • Severe chest indrawing <br> • Fever (≥ 37.5°C) <br> • Low body temperature (< 35.5°C) <br> • Movement only when stimulated | **<span style="color:red">PINK</span>** | **VERY SEVERE DISEASE** | • Give first dose of IM antibiotics. <br> • Treat to prevent low blood sugar. <br> • Keep the infant warm on the way. <br> • **Refer URGENTLY to hospital**. |

---

> [!warning] Diagram Alert
> A flowchart demonstrating the IMNCI assessment algorithm for a sick young infant up to 2 months of age, starting from assessing danger signs (convulsions, poor feeding, lethargy, abnormal temperature, fast breathing, chest indrawing) leading to the color-coded triage classification (Pink - Very Severe Disease, Yellow - Local Bacterial Infection, Green - No Disease) and corresponding immediate referral and treatment steps.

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
