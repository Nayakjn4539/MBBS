---
status: pending
tags: []
subject: Community medicine
topic: Disaster Management
up: 508
---

# What is ‘Triage’ in disaster management

### **Triage in Disaster Management**

The word *triage* is of French origin, meaning selection or categorization. In disaster management, it refers to the process of **rapidly classifying the injured based on the severity of their injuries and the likelihood of their survival** with prompt medical intervention. 

Triage provides the maximum benefit to the greatest number of injured individuals in a mass casualty situation. It is ideally carried out at the site of the disaster to determine transportation priority and hospital admission.

#### **Core Principle of Triage**
*   <u>**Suspension of Routine Rules:**</u> The standard medical principle of *"first come, first treated"* is **not followed** in mass emergencies.
*   <u>**Prognosis-Based Priority:**</u> Higher priority is granted to victims whose immediate or long-term prognosis can be dramatically improved by simple intensive care. Patients requiring a great deal of attention with questionable benefit receive the lowest priority.

---

### **The Triage Process**

The triage process involves rapid assessment and systematic sorting. It consists of the following steps:
1. **Triage Sieve:** A quick initial survey used to separate the dead and the walking wounded from the injured.
2. **Triage Sort:** The remaining casualties are clinically assessed and formally allocated to specific priority categories.
3. **Tagging:** Every victim is identified using a standardized triage tag or colored flagging. These tags display the patient's name, age, place of origin, triage category, diagnosis, and initial treatment.

> [!warning] Diagram Alert
> Flowchart illustrating the Triage Sieve and Triage Sort process, followed by the four-color tagging system at a disaster site.

---

### **Color Coding System for Triage Priorities**
The most widely and internationally accepted triage classification uses a **four-color code system** to prioritize care and transport.

| Triage Category | Color Code | Patient Status / Injury Severity | Required Action & Timeframe |
| :--- | :---: | :--- | :--- |
| **Highest Priority** | **Red** | Severely injured but have a high chance of survival if treated immediately. | Immediate resuscitation or limb/life-saving surgery within the **next 6 hours**. |
| **Medium / High Priority** | **Yellow** | Moderately injured patients who require care but can safely wait a short time. | Possible resuscitation or limb/life-saving surgery within the **next 24 hours**. |
| **Low Priority** | **Green** | Minor illnesses or injuries; these are the **ambulatory patients** (walking wounded). | Treated at their own homes to avoid social dislocation and hospital strain. |
| **Least Priority** | **Black** | **Dead and moribund** patients; injuries are so severe that survival is unlikely even with maximal care. | Palliative care (if alive); removal to mortuary area. |

> **💡 Mnemonic to remember the Triage Color Codes (Like a Traffic Light!):**
> *   **R**ed = **R**esuscitate immediately! (Stop and treat).
> *   **Y**ellow = **Y**ield (Wait a little, they are stable for now).
> *   **G**reen = **G**o! (Ambulatory, walking wounded).
> *   **B**lack = **B**eyond help (Dead or moribund).

---

### **Types of Triage**

1. **Simple Triage:** Used at the scene of mass casualties to sort patients into those who need critical attention/immediate transport and those with less serious injuries, aided by colored flagging.
2. **Rapid Triage (S.T.A.R.T. Method):** Stands for **S**imple **T**riage **a**nd **R**apid **T**reatment. This system is designed to be performed by lightly-trained laymen and emergency personnel. It has been field-proven in major incidents like train wrecks and bus accidents.
3. **Reverse Triage:** A specific scenario where the **less wounded are treated in preference to the more severely wounded**. 
    *   *Usage:* In situations where medical resources are severely limited, to conserve them for those highly likely to survive. It is also used in war/military settings to return slightly injured soldiers back to combat as quickly as possible.

---

**🩺 Clinical Relevance:**
During a disaster, establishing a "triage area" or "victim collection center" immediately after rescue is critical to stabilize patients, clear respiratory tracts, and control bleeding. Designating an experienced physician, nurse, or paramedic as the "Triage Officer" prevents chaos, ensures that local health facilities are not overwhelmed by minor injuries, and directs life-saving surgical resources exclusively to "Red Tag" patients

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
