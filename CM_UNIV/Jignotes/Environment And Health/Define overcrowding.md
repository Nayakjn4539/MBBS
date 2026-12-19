---
status: pending
tags: []
subject: Community medicine
topic: Environment And Health
up: 485
---

# Define overcrowding

### **Definition of Overcrowding**
Overcrowding refers to a situation in which *more people are living within a single dwelling than there is space for*, resulting in restricted movements, compromised privacy, impossible hygiene maintenance, and difficult rest and sleep. 

### **Accepted Standards and Criteria**
Overcrowding is determined based on three primary accepted standards.

**1. Persons per Room Criterion**
The degree of overcrowding is best expressed as the number of persons per room. 

| Number of Rooms | Maximum Number of Persons Allowed |
| :--- | :--- |
| **1 room** | 2 persons |
| **2 rooms** | 3 persons |
| **3 rooms** | 5 persons |
| **4 rooms** | 7 persons |
| **5 or more rooms** | 10 persons (add 2 for each additional room) |

**2. Floor Space Criterion**
The floor space standard strictly dictates how many individuals can safely occupy a specific area.

| Floor Space (in sq. ft.) | Maximum Number of Persons Allowed |
| :--- | :--- |
| **110 sq. ft. or more** | 2 persons |
| **90 - 100 sq. ft.** | 1.5 persons |
| **70 - 90 sq. ft.** | 1 person |
| **50 - 70 sq. ft.** | 0.5 person |
| **Under 50 sq. ft.** | Nil (0) |

*Age-based Unit Counting Rule:*
*   Infants **under 12 months** are *not counted* (0 unit).
*   Children between **1 to 10 years** are counted as a *half unit* (0.5 person).
*   Individuals **above 10 years** are counted as *one unit* (1 person).

**3. Sex Separation Criterion**
Overcrowding is considered to exist if **two persons over 9 years of age**, of opposite sexes, who are *not* husband and wife, are obliged to sleep in the same room.

> **Mnemonic to remember Overcrowding Criteria: S-P-A-C-E**
> *   **S**ex separation (>9 years, opposite sex sharing room = overcrowded)
> *   **P**ersons per room (1 room = 2, 2 = 3, 3 = 5...)
> *   **A**ge rules (<1 yr = 0, 1-10 yrs = 0.5, >10 yrs = 1)
> *   **C**alculate **E**xact Floor Space (>110 sq.ft = 2 persons)

> [!warning] Diagram Alert
> A flowchart or visual diagram illustrating the 3 main criteria for overcrowding: Persons per room, Floor Space, and Sex Separation, along with their respective thresholds and age counting rules.

### **Clinical Relevance & Health Hazards**
Overcrowding acts as a severe psychosocial and physical stressor that poses major threats to individual and community health:
*   **Physical Hazards:** It drastically promotes the rapid spread of infectious diseases. It is primarily linked to outbreaks of respiratory infections (such as tuberculosis, influenza, and diphtheria) and skin/surface infections (such as scabies, impetigo, ringworm, and louse infestation). High general morbidity, infant mortality, and adult mortality rates are consistently observed in substandard, overcrowded housing.
*   **Psychological Hazards:** The lack of personal space acts as a profound stressor, leading to severe irritability, frustration, sleep deprivation, anxiety, and various psychosomatic and mental disorders.
*   **Social Hazards:** The complete absence of privacy significantly contributes to violence, unhappiness, school dropouts, juvenile delinquency, drug abuse, and other anti-social acts within the community.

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
