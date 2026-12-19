---
status: pending
tags: []
subject: Community medicine
topic: Environment And Health
up: 461
---

# Enumerate the indicators of housing

### **Indicators of Housing**

Housing indicators are essential tools used widely for the measurement of the quality of life and residential environment of a community. They are broadly classified into three main categories: **P**hysical, **E**conomic, and **S**ocial.

#### **1. Physical Indicators**
These indicators assess the structural metrics and the basic environmental quality of the dwelling itself:
*   **Space measurements:** Floor space, cubic space, room height, persons per room, and rooms per dwelling.
*   **Environmental quality:** Adequacy of air, light, water, noise levels, and sewage disposal facilities.

#### **2. Economic Indicators**
These are financial parameters associated with acquiring and maintaining the housing facility:
*   Cost of the building.
*   Rental levels.
*   Taxes.
*   Overall expenditure on housing.

#### **3. Social Indicators**
Proposed at a UN inter-regional seminar on the Social Aspects of Housing (1975), these are further sub-classified into three critical areas that evaluate the socio-medical impact of the housing environment:

**A. Indicators related to the Prevention of Illness**
*   Frequency of illness due to inadequate sewage and garbage collection.
*   Frequency of illness associated with a contaminated water source.
*   Frequency of insect-borne diseases.
*   Frequency of illness due to overcrowding.
*   Frequency of illness due to accidents (domestic hazards).
*   Frequency of illness due to proximity to animals.
*   Access to a medical facility.

**B. Indicators related to Comfort**
*   *Thermal* comfort.
*   *Acoustic* (noise) comfort.
*   *Visual* (lighting) comfort.
*   *Spatial* comfort.

**C. Indicators related to Mental Health and Social Well-being**
*   Frequency of suicides in the neighborhood.
*   Presence of neglected and abandoned youth in the neighborhood.
*   Drug abuse (including alcohol) rates in the neighborhood.

---

**Mnemonics for easy retention:**
*   *Main Classification:* **P.E.S.** ➔ **P**enguins **E**njoy **S**wimming
    *   **P**hysical
    *   **E**conomic
    *   **S**ocial
*   *Sub-types of Social Indicators:* **I.C.M.** ➔ **I**ce **C**ream **M**elts
    *   **I**llness prevention
    *   **C**omfort
    *   **M**ental health & social well-being

---

**Clinical Relevance:**
Assessing housing indicators is crucial for public health surveillance and community diagnosis. Poor physical indicators (like a high number of persons per room) directly correlate with the rapid spread of respiratory droplet infections such as Tuberculosis, Influenza, and Diphtheria. Similarly, poor social indicators related to the neighborhood environment alert physicians to a higher community risk of psychosomatic disorders, depression, violence, and substance abuse, emphasizing the need for psychosocial rehabilitation interventions. 

> [!warning] Diagram Alert
> A hierarchical tree flowchart showing the main heading "Indicators of Housing" branching down into three primary boxes: "Physical", "Economic", and "Social". The "Social" box further sub-divides into three distinct branches: "Prevention of Illness", "Comfort", and "Mental Health & Social well-being"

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
