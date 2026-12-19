---
status: pending
tags: []
subject: Community medicine
topic: Principles Of Epidemiology And Epidemiological Methods
up: 82
---

# Pre current disinfection

### **Pre-current (Prophylactic) Disinfection**

**Definition:** Pre-current disinfection is the application of disinfective measures *prior to the occurrence or appearance of an infectious agent*. 

**Synonym:** It is widely known in epidemiology as **_Prophylactic Disinfection_**.

**Core Objective:** The primary aim is to proactively destroy pathogenic microorganisms in the environment or on potential vehicles of transmission *before* they can enter a susceptible human host.

#### **Classic Examples**
The three most universally cited examples of pre-current disinfection in public health practice are:
1. **Chlorination of water:** Routine disinfection of drinking water supplies to prevent water-borne diseases like cholera and typhoid.
2. **Pasteurization of milk:** Heating milk to kill potentially harmful pathogens (like *Brucella* or *Salmonella*) before it reaches the consumer.
3. **Handwashing:** Routine hand hygiene with soap or disinfectants before handling food, performing surgery, or examining patients.

#### **Mnemonic**
> **C-H-A-P**
> * **C**hlorination of water
> * **H**andwashing
> * **A**nd
> * **P**asteurization of milk

> [!warning] Diagram Alert
> Flowchart illustrating the timeline of disinfection types: Pre-current (Before infection) -> Concurrent (During infection) -> Terminal (After infection ends)

#### **Differentiating Types of Disinfection in Epidemiology**
To master this concept for exams, always understand how pre-current disinfection fits into the broader timeline of disease control alongside concurrent and terminal disinfection.

| **Type of Disinfection** | **Timing** | **Description** | **Key Examples** |
| :--- | :--- | :--- | :--- |
| **<u>Pre-current (Prophylactic)</u>** | **Before** infection | Done routinely before the appearance of the infectious agent to prevent transmission. | Chlorination of water, pasteurization of milk, routine handwashing. |
| **<u>Concurrent</u>** | **During** infection | Application of disinfective measures as soon as infectious material is discharged from the body of an infected person. | Disinfecting urine, feces, vomitus, contaminated linen, or gloves while the patient is actively sick. |
| **<u>Terminal</u>** | **After** infection | Done after the patient has died, been transferred/discharged, or ceased to be a source of infection. | Airing/sunning rooms, cleaning beds, floors, and furniture after patient discharge. |

#### **Clinical & Public Health Relevance**
* **Primary Prevention:** Pre-current disinfection is fundamentally a tool for **primary prevention**. It removes the possibility that a disease will ever occur by attacking the channels of transmission (water, milk, hands) before the pathogen can lodge into a susceptible host.
* **Community Health Impact:** Routine prophylactic measures like chlorination and pasteurization are credited with the massive historical decline in gastrointestinal and zoonotic infections long before the advent of antibiotics.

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
