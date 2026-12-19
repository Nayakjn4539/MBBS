---
status: pending
tags: []
subject: Community medicine - kpark
topic: Principles Of Epidemiology And Epidemiological Methods
up: 30.2
---
# What is precurrent and concurrent disinfection Give example

### 1. Precurrent (Prophylactic) Disinfection
*   **Definition:** It is the application of disinfective measures _**prior**_ to the occurrence of an infection. 
*   **Core Objective:** To proactively destroy pathogenic organisms in the environment before they can enter a susceptible human host. 
*   **Examples:**
    *   **Chlorination** of drinking water to prevent water-borne outbreaks.
    *   **Pasteurization** of milk to eliminate milk-borne pathogens.
    *   Routine **handwashing** by healthcare workers and the general public to maintain asepsis.

### 2. Concurrent Disinfection
*   **Definition:** It is the immediate application of disinfective measures _**as soon as possible**_ after the discharge of infectious material from the body of an infected person, or after the soiling of articles with such infectious discharges.
*   **Core Objective:** The disease agent is destroyed as soon as it is released from the body, thereby immediately halting the further spread of the agent in the surrounding environment.
*   **Examples:**
    *   Immediate disinfection of **urine, feces, and vomit** of an actively sick patient.
    *   Disinfection of **contaminated linen, clothes, and wound dressings**.
    *   Disinfection of used **gloves, aprons, and hands** of healthcare workers handling the patient throughout the course of an illness.

---

### Summary Comparison

| Feature | Precurrent Disinfection | Concurrent Disinfection |
| :--- | :--- | :--- |
| **Synonym** | Prophylactic disinfection | Immediate disinfection |
| **Timing** | *Before* the infection occurs | *During* the course of an active illness |
| **Target** | General environment (water, milk, hands) | Patient's immediate surroundings and infectious discharges |
| **Examples** | Chlorination of water, Pasteurization | Disinfection of feces, vomit, soiled linen |

---

### Mnemonic

To easily remember the difference between the two, use this funny phrase:
👉 **"PRE-medicate the milk, CON-tain the crap!"**
*   <u>PRE</u>current = <u>PRE</u>vention (Pasteurizing milk, chlorinating water *before* anyone gets sick).
*   <u>CON</u>current = <u>CON</u>taining the *current* mess (Disinfecting vomit, feces, and soiled linen *currently* coming out of the patient).

---

### **Clinical Relevance**

*   **Public Health:** Precurrent disinfection is the absolute backbone of community medicine. Providing chlorinated water and pasteurized milk single-handedly prevents massive outbreaks of devastating water-borne (e.g., Cholera, Typhoid) and milk-borne infections.
*   **Hospital Infection Control:** Concurrent disinfection is paramount when isolating and managing infectious patients in hospital wards. Proper disposal and immediate disinfection of a Tuberculosis patient's sputum or a Cholera patient's stool prevents devastating **nosocomial (hospital-acquired) infections** from spreading to other vulnerable patients and healthcare staff.

> [!warning] Diagram Alert
> Timeline flowchart illustrating Precurrent Disinfection occurring in the Pre-pathogenesis phase, and Concurrent Disinfection occurring in the Pathogenesis phase during the active shedding of the infectious agent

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
