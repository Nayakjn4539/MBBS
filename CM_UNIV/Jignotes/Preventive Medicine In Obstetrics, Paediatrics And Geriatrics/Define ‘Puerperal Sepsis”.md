---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 339
---

# Define ‘Puerperal Sepsis”

### **Definition**
<u>**Puerperal Sepsis**</u> is defined as an infection of the genital tract that occurs **within 3 weeks** after delivery. 

---

### **Epidemiological & Host Factors**
*   **Source of Infection:** Introduction of pathogens into the genital tract during or after childbirth.
*   **Risk Factors:** 
    *   Poor personal hygiene and unsterile/septic procedures during delivery.
    *   Untreated pre-existing reproductive tract infections.
    *   Deliveries conducted by untrained personnel (Traditional Birth Attendants/Dais) under unhygienic conditions.

---

### **Clinical Picture**
The presentation of puerperal sepsis is classic and indicates acute inflammation of the female reproductive organs (ovaries, fallopian tubes, endometrium, cervix, and vagina). 
*   **Fever:** Sudden rise in body temperature.
*   **Tachycardia:** Elevated pulse rate.
*   **Lochia:** Foul-smelling vaginal discharge.
*   **Pain:** Marked pain and tenderness in the lower abdomen.
*   **Discharge:** Persistent leukorrhea that may last for years if left untreated.

> **Mnemonic for Clinical Features:** 
> Remember **"FOUL P"** to catch a puerperal infection!
> *   **F**ever
> *   **O**dorous (foul-smelling) lochia
> *   **U**ncomfortable lower abdomen (pain & tenderness)
> *   **L**eukorrhea
> *   **P**ulse rate increased (Tachycardia)

---

### **Complications & Maternal Impact**
Puerperal sepsis is a major contributor to maternal morbidity and mortality. If not treated promptly, it can lead to devastating long-term consequences:
1.  **Maternal Mortality:** Accounts for approximately **15% of maternal deaths** (direct obstetric cause).
2.  **Sterility:** Can result from acute or chronic salpingitis (inflammation of the fallopian tubes) causing tubal blockage.
3.  **Malignancy Risk:** Chronic infection of the cervix predisposes the mother to cervical cancer.

---

### **Prevention & Control**
Puerperal sepsis is highly preventable with simple, cost-effective measures.
*   **Aseptic Techniques:** Strict attention to asepsis before, during, and after delivery is mandatory. This is especially critical in domiciliary (home) midwifery services.
*   **The "5 Cleans" of Safe Delivery:** Ensuring these practices can drastically reduce the incidence of puerperal sepsis:
    1.  Clean hands (of the birth attendant)
    2.  Clean delivery surface
    3.  Clean cord cut (using a sterile blade/instrument)
    4.  Clean cord tie
    5.  Clean cord stump (no unsterile applicants)

| **Level of Prevention** | **Key Interventions** |
| :--- | :--- |
| **Primary** | Training of local *dais*, enforcing the "5 Cleans", promoting institutional deliveries, and treating pre-existing RTIs. |
| **Secondary** | Early recognition of fever and foul-smelling lochia, prompt initiation of broad-spectrum antibiotics. |
| **Tertiary** | Surgical or medical management of chronic salpingitis to prevent permanent sterility. |

---

### **Clinical Relevance**
During the postnatal examination (especially within the first 3 weeks), a healthcare worker must routinely check the mother's temperature, pulse, and the character of her lochia. A foul-smelling discharge accompanied by lower abdominal tenderness should immediately raise a red flag for puerperal sepsis, requiring urgent antibiotic intervention to prevent fatal septicemia or permanent tubal damage.

> [!warning] Diagram Alert
> Flowchart illustrating the pathway from unhygienic delivery practices to the onset of puerperal sepsis, branching into its severe long-term complications (sterility, cervical cancer) and maternal mortality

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
