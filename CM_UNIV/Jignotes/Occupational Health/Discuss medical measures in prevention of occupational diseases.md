---
status: pending
tags: []
subject: Community medicine
topic: Occupational Health
up: 525
---

# Discuss medical measures in prevention of occupational diseases

### **Medical Measures for Prevention of Occupational Diseases**

The foundation of an efficient occupational health service relies heavily on medical measures. These measures are designed to fit the right worker to the right job, ensure early detection of any health deviations, and provide ongoing care. 

Here is the complete breakdown of the seven essential medical measures used to prevent occupational diseases.

***

#### **Funny & Easy Mnemonic to Remember the 7 Measures!**
> **P**oor **P**atients **M**ust **N**ever **S**wallow **M**onkey **H**air!
*   **P** = **P**re-placement Examination
*   **P** = **P**eriodical Examination
*   **M** = **M**edical and Health Care Services
*   **N** = **N**otification
*   **S** = **S**upervision of Working Environment
*   **M** = **M**aintenance and Analysis of Records
*   **H** = **H**ealth Education and Counselling

***

### **1. Pre-Placement Examination**
This is the absolute foundation of an occupational health service. It is conducted *before* or *at the time* of employment.
*   **Objective:** To place the **"right man in the right job"** so that the worker can perform duties efficiently without detriment to his health. This is the core concept of **_Ergonomics_**.
*   **Components:** 
    *   Detailed medical, family, occupational, and social history.
    *   Thorough physical examination.
    *   Biological and radiological investigations: Chest X-ray, ECG, vision testing, urine and blood examination, and special tests for endemic diseases.
*   **Importance:** It serves as a useful baseline/benchmark for future comparisons to detect any occupational deterioration.

### **2. Periodical Examination**
Occupational diseases take months or even years to develop. Their slow progression often leads to non-recognition in early stages.
*   **Objective:** Early diagnosis and prompt treatment (Secondary Level of Prevention).
*   **Execution:** Workers are routinely examined to assess physical and mental efficiency, supplemented by biological and radiological tests. 
*   **Frequency:** Depends strictly on the type of occupational exposure.

| **Type of Occupational Exposure** | **Frequency of Examination** |
| :--- | :--- |
| **Most general exposures** | Annually |
| **Lead, Radium, and Toxic dyes** | Monthly |
| **Irritant chemicals (e.g., Dichromates)** | Daily |

### **3. Medical and Health Care Services**
Providing direct medical care is a basic function of occupational health. 
*   **First Aid Services:** Properly applied first aid on-site reduces suffering, limits disability, and hastens recovery.
*   **Treatment & Immunization:** Acute or chronic injuries/diseases must be treated promptly. Immunization programs against preventable communicable diseases (e.g., Tetanus, Hepatitis B) are an accepted and necessary function. 
*   **Job Rotation:** If a worker develops an occupational hazard, their job must be changed appropriately.

### **4. Notification**
Notification is a statutory requirement under National Laws (e.g., The Factories Act 1948, Mines Act 1952).
*   **Objective:** To initiate immediate preventive and protective measures and to investigate working conditions causing the disease. 
*   **Scope:** Under the Factories Act, 29 specific occupational diseases (like Silicosis, Anthracosis, Byssinosis, and Asbestosis) are strictly notifiable. 

### **5. Supervision of Working Environment**
Periodic inspection of the workplace is crucial for preventing disabilities.
*   **Role of the Physician:** The industrial physician must frequently visit the factory to evaluate aspects like temperature, lighting, ventilation, humidity, noise, air pollution, and sanitation. 
*   **Collaboration:** The physician should enlist the help of safety engineers, industrial hygienists, and psychologists to assess occupational physiology (e.g., fatigue, shift-work stress, heavy lifting). 

### **6. Maintenance and Analysis of Records**
Proper records are essential for the planning, development, and efficient operation of the health service.
*   **Vital Records:** Worker’s personal health record and occupational disability record.
*   **Analysis:** Compilation and review of these records help in assessing inherent hazards and improving preventive strategies. 

### **7. Health Education and Counselling**
Education should ideally begin *before* the worker enters the factory setting.
*   **Topics Covered:** Risks involved in the specific industry, proper use of personal protective equipment (masks, gloves, barrier creams), and simple rules of personal hygiene (hand-washing, clean clothes).
*   **Tools:** Constant reminders through charts, posters, and handbills.
*   **Objective:** To assist the worker in adapting to their working and community environment safely.

***

> [!warning] Diagram Alert
> A comprehensive flowchart depicting the continuous cycle of Medical Measures in Occupational Health, starting from Pre-placement examination, leading into the working environment with Periodic exams and Environmental supervision, supported by Medical care and Records maintenance, and culminating in Notification and Health education.

***

### **💡 Clinical Relevance**
In clinical occupational health practice, **Lead Poisoning** and **Pneumoconioses (like Silicosis)** demonstrate the crucial need for these medical measures. 
*   *Without pre-placement exams*, a worker with pre-existing mild asthma might be placed in a cotton mill, rapidly developing severe **Byssinosis**. 
*   *Without periodical exams*, a worker exposed to lead might not be diagnosed until they develop irreversible **Lead palsy (wrist drop)** or severe **Lead colic**. Routine monthly screening for urinary coproporphyrin or basophilic stippling of RBCs catches the toxicity *before* clinical symptoms appear.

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
