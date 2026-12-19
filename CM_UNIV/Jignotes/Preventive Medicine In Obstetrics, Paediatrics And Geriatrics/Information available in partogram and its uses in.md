---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 330
---

# Information available in partogram and its uses in

*Note: While the provided sources highlight the essential use of the partograph for managing labour at peripheral health centers, the specific details regarding its contents and practical applications described below are drawn from external medical knowledge. You may want to independently verify this information.*

### **The Partogram (Partograph)**
A partogram is a simple, cost-effective, and graphical recording tool used to monitor the progress of labour and the condition of the mother and fetus in a single visual frame. 

> [!warning] Diagram Alert
> A standard WHO partogram chart displaying maternal and fetal parameters, with a clear depiction of the cervical dilatation graph showing the 'Alert Line' and 'Action Line' plotted against time.

### **Information Available in a Partogram**
The partogram is broadly divided into three main sections: Fetal condition, Progress of labour, and Maternal condition. 

| **Component** | **Parameters Recorded** | **Frequency of Recording** |
| :--- | :--- | :--- |
| **Patient Information** | Name, Gravida/Para, Hospital number, Date/Time of admission, Time of ruptured membranes. | At admission |
| **Fetal Condition** | **Fetal Heart Rate (FHR):** Normal baseline is 120-160 bpm.<br>**Amniotic Fluid:** Clear (C), Meconium stained (M), Blood stained (B), or Absent (A).<br>**Molding of Skull:** Overlapping of fetal skull bones (Grade 0 to 3+). | FHR: Every 30 mins<br>Fluid/Molding: Every vaginal exam (usually 4 hourly) |
| **Progress of Labour** | **Cervical Dilatation:** Plotted in cm (starts from 4 cm, the active phase).<br>**Descent of Head:** Measured by abdominal palpation (fifths above pelvic brim).<br>**Uterine Contractions:** Number of contractions per 10 minutes and their duration (plotted with different shading patterns for mild, moderate, and strong). | Cervix/Descent: Every 4 hours<br>Contractions: Every 30 mins |
| **Maternal Condition** | **Vital Signs:** Pulse, Blood Pressure, Temperature.<br>**Urine Output:** Volume, presence of protein, and ketones.<br>**Drugs/IV Fluids:** Oxytocin drip rate (drops/min) and any other medications given. | Pulse: 30 mins, BP/Temp: 4 hourly<br>Urine/Drugs: As and when administered/passed |

---

### **Mnemonics to Remember Partogram Components**

To easily remember what to plot on a partogram, remember the funny mnemonic: 
**"F-A-C-T-S of M-O-M"**
*   **F** – **F**etal Heart Rate 
*   **A** – **A**mniotic fluid color 
*   **C** – **C**ervical dilatation & **C**ontractions
*   **T** – **T**ime
*   **S** – **S**kull molding 
*   **M** – **M**aternal vitals (Pulse, BP, Temp)
*   **O** – **O**xytocin and other drugs
*   **M** – **M**aternal urine (Volume, Protein, Ketones)

---

### **Uses of Partogram in Peripheral Hospitals (PHCs/CHCs/Sub-centers)**

The partogram is an essential component of intranatal care at sub-centers and Primary Health Centers (PHCs) wherever delivery facilities are available. 

1. **Early Detection of Abnormal Labour:** It acts as an early warning system. The cervical dilatation graph features an **Alert Line** and an **Action Line** (spaced 4 hours apart). 
2. **Standardized Decision Making for Referral:** If the cervical dilatation curve crosses the *Alert Line*, it signals to the Auxiliary Nurse Midwife (ANM) or Medical Officer that the labour is delayed and the patient must be referred to a First Referral Unit (FRU) or higher center. 
3. **Prevention of Obstructed Labour:** By tracking contractions and fetal skull molding, healthcare workers can recognize cephalopelvic disproportion early, preventing prolonged obstructed labour.
4. **Structured Handover:** In peripheral setups where shift changes occur, a completely filled partogram provides a clear, at-a-glance summary of the labour progress to the next healthcare provider.
5. **Quality Assurance & Audit:** It serves as a medico-legal document and an audit tool to ensure that labour was managed safely and scientifically without unnecessary interventions.

---

### **Clinical Relevance**
Prolonged and obstructed labour is a leading direct cause of maternal mortality and perinatal mortality. By strictly maintaining a partogram at peripheral hospitals, catastrophic complications such as **uterine rupture, obstetric fistula, postpartum hemorrhage (PPH), and fetal asphyxia** can be dramatically reduced. It empowers ground-level workers to make timely, life-saving referral decisions rather than waiting for dangerous clinical symptoms to appear.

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
