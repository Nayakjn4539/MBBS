---
status: pending
tags: []
subject: Community medicine
topic: Disaster Management
up: 509
---

# Explain how Triage is done in a disaster

### **Triage in Disaster Management**

**Triage** (from the French word meaning *selection* or *categorization*) consists of rapidly classifying the injured on the basis of the severity of their injuries and the likelihood of their survival with prompt medical intervention. 

The primary objective of triage is to provide the **maximum benefit to the greatest number of injured** in a mass casualty situation. 

#### **Core Principles of Triage**
*   The conventional medical principle of *"first come, first treated"* is **not** followed in mass emergencies.
*   Higher priority is granted to victims whose immediate or long-term prognosis can be dramatically affected by simple, intensive care.
*   Patients requiring a massive amount of attention with questionable benefit are given the lowest priority.
*   Triage yields the best results when it is carried out exactly at the **site of the disaster**, allowing for optimal determination of transportation priority and hospital admission.

---

#### **The Four-Color Code Triage System**
The most widely accepted international classification uses a four-color code system to categorize victims rapidly. 

| **Color Code** | **Priority Level** | **Patient Condition & Action Required** |
| :--- | :--- | :--- |
| **Red** | Highest Priority | **Immediate** resuscitation or limb/life-saving surgery required within the next **6 hours**. |
| **Yellow** | High Priority | **Delayed** care; possible resuscitation or limb/life-saving surgery needed within the next **24 hours**. |
| **Green** | Low Priority | **Ambulatory** patients with minor illnesses or injuries. |
| **Black** | Least Priority | **Dead or moribund** (dying) patients whose injuries are too severe to survive. |

> **🔥 Mnemonic to remember the Triage Colors & Meanings:**
> *   **R**ed = **R**ight Now!
> *   **Y**ellow = **Y**ou can wait a bit.
> *   **G**reen = **G**o walk! 
> *   **B**lack = **B**eyond help.

---

#### **Steps at the Disaster Site**
Triage implementation typically follows two quick sequential steps:
1.  **Triage Sieve:** A rapid initial survey to separate the dead and the "walking wounded" (ambulatory) from the severely injured.
2.  **Triage Sort:** The remaining casualties are systematically assessed and allocated into the appropriate color-coded categories.

> [!warning] Diagram Alert
> Flowchart depicting the algorithm of the S.T.A.R.T. (Simple Triage and Rapid Treatment) triage system, showing the sorting pathways based on respiration, perfusion, and mental status

---

#### **Types of Triage**
Depending on the scenario and the available resources, triage can be classified into:

1.  **Simple Triage:** 
    Used at the scene of a mass casualty to quickly sort patients into those who need critical attention and immediate transport versus those with less serious injuries. It is usually aided by colored flagging or printed tags.
2.  **Rapid Triage (S.T.A.R.T.):** 
    Stands for *Simple Triage and Rapid Treatment*. It is a field-proven system (used in bus accidents, train wrecks) designed to be performed rapidly by lightly-trained laymen and emergency personnel.
3.  **Reverse Triage:** 
    A situational departure from standard triage where the *less wounded* are treated in preference to the more severely wounded. 
    *   *Military setting:* To rapidly return lightly wounded soldiers back to combat.
    *   *Extreme resource limitation:* To conserve strictly limited medical resources for those who are most likely to survive.

---

#### **Tagging of Victims**
Triage is incomplete without proper tagging. Without a method to identify victims and their assigned priority, handling mass casualties becomes confusing and laborious. 

*   **Standardized Tags:** Every patient must be identified with a color-coded tag stating their **name, age, place of origin, triage category, diagnosis, and initial treatment** given. 
*   This ensures seamless handover when the patient is transported from the disaster site to the referral hospital.

> **💡 Clinical Relevance:**
> In a disaster, the emotional pressure on the medical coordinator is immense. You will see critically mutilated patients crying for help. However, dedicating all your time and resources to a single moribund patient (Black category) might cost the lives of five salvageable patients (Red category) bleeding out nearby. **Strict adherence to the triage protocol saves the maximum number of lives.**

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
