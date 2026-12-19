---
status: pending
tags: []
subject: Pathology
topic: Liver And Gall Bladder
up: 659
---

# Acute Cholecystitis

Acute cholecystitis is defined as the acute [[inflammation]] of the gallbladder wall. It is a common surgical emergency and a frequent complication of gallstone disease. 

### Pathogenesis and Etiology

The development of acute cholecystitis typically follows a highly predictable sequence of obstructive and inflammatory events:
*   **Mechanical Obstruction:** The primary event is the impaction of a gallstone in the cystic duct or the neck of the gallbladder. 
*   **Dilatation and Ischemia:** This blockage causes continuous dilatation of the gallbladder. The resulting increase in intraluminal pressure leads to pressure ischemia of the mucosal wall.
*   **Secondary Infection:** The static, ischemic environment facilitates bacterial overgrowth, most commonly by *[[Escherichia coli]]*, which triggers a robust cascade of acute inflammation.

> [!warning] Diagram Alert
> Pathogenesis of acute cholecystitis showing an impacted stone in the cystic duct leading to gallbladder distension, pressure ischemia, bacterial overgrowth, and wall inflammation

### Morphologic Features

#### Gross Pathology
*   The gallbladder is characteristically distended and tense.
*   The serosal surface is coated with a fibrinous exudate and displays marked [[congestion]] and hemorrhages.
*   The internal mucosa appears bright red and inflamed.
*   The lumen is typically filled with pus mixed with green [[bile]].

#### Microscopic Pathology
*   The gallbladder wall exhibits marked inflammatory edema, vascular congestion, and a prominent neutrophilic exudate.
*   Frank [[abscesses]] may be visible within the tissue layers of the wall.

### Clinical Presentation and Laboratory Findings

Patients classically present with an acute abdomen requiring rapid clinical and laboratory evaluation. 

**Mnemonic to remember the clinical presentation: "PAIN"**
*   **P** - Pain (Severe right upper quadrant pain, often radiating to the right scapula)
*   **A** - [[Alkaline phosphatase]] elevation
*   **I**  - Inflammation ([[Fever]] & [[Leukocytosis]])
*   **N** - Nausea & [[Vomiting]]

| Category | Finding | Description / Notes |
| :--- | :--- | :--- |
| **Symptoms** | Right upper quadrant pain | Severe, often radiating to the right scapula. |
| | Constitutional symptoms | Fever, nausea, and vomiting. |
| **Physical Signs** | Peritoneal irritation | Presence of guarding and hyperaesthesia. |
| | Palpable mass | The gallbladder is tender and may be palpable. |
| | [[Jaundice]] | Slight jaundice may occasionally be observed. |
| **Laboratory** | Complete Blood Count | Reveals leukocytosis with neutrophilia. |
| | [[Liver Function Tests]] | Elevated serum alkaline phosphatase due to associated duct damage. |

### Complications and Variants

If left untreated, the inflammatory process progresses and can lead to severe, life-threatening complications:
*   **Gallbladder rupture:** A high risk exists if the condition is left untreated.
*   **Empyema of the gallbladder:** Occurs when complete obstruction of the cystic duct causes the lumen to fill entirely with a purulent exudate.
*   **Gangrenous cholecystitis:** Severe [[Acute Limb ischemia|ischemia]] and inflammation cause gangrenous necrosis of the wall, which frequently leads to frank perforation into the peritoneal cavity.
*   **Other Sequelae:** Formation of a biliary fistula, peritoneal adhesions, and recurrent inflammatory attacks.

### Management Principles

*   **Surgical Intervention:** Early [[cholecystectomy]] performed within the first three days carries a mortality rate of less than 0.5% and effectively prevents serious complications like perforation, biliary fistula, and adhesions.
*   **Medical Management:** While conservative medical treatment can resolve the acute inflammatory episode, the risk of disease recurrence remains significant.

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
