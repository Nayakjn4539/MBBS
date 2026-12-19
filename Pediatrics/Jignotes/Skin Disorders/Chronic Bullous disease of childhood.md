---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 527
---

### Chronic Bullous Disease of Childhood

#### Definition and Pathogenesis
Chronic bullous disease of childhood is an autoimmune IgA-mediated blistering disorder that typically presents in the pediatric population. 
*   It is histologically characterized by a classic dermoepidermal split resulting in blister formation.

#### Epidemiology
*   **Age of onset:** The condition is predominantly seen in children who are less than 5 years of age.

#### Clinical Features
The clinical presentation is highly characteristic and helps differentiate it from other bullous disorders.
*   **Primary Lesions:** Patients develop intensely itchy, tense bullae that erupt on a background of erythematous skin.
*   **Pattern of Spread:** New blisters typically appear in a ring-like fashion around older, resolving lesions. This unique grouping produces the pathognomonic "string of pearl" appearance.
*   **Sites of Predilection:** 
    *   Lesions are frequently grouped around orifices (perioral area, perinasal area, perigenital area, and perianal area).
    *   Other commonly affected areas include the lower abdomen, buttocks, knees, and elbows.
*   **Mucosal Involvement:** Oral mucosal involvement is observed in approximately 50% of affected patients.

> [!warning] Diagram Alert
> illustration of a child showing the typical periorificial, abdominal, and extensor distribution of tense bullae with a zoomed-in view of the string of pearls configuration

#### Disease Course and Prognosis
*   **Natural History:** The illness is typically self-limiting.
*   **Resolution:** Lesions generally resolve spontaneously within 2 years of the initial disease onset.

#### Management
The treatment approach depends heavily on the severity and extent of the skin lesions.

| Disease Severity | Recommended Therapy | Dosage / Notes |
| :--- | :--- | :--- |
| **Mild disease** | [[Dapsone]] | 1–2 mg/kg |
| **Extensive disease** | Oral corticosteroids | Administered systemically to control widespread eruptions |

#### Mnemonic
To easily remember the key high-yield exam facts for Chronic bullous disease of childhood, use the mnemonic **PEARLS**:
*   **P**eriorificial distribution & **P**earls ("string of pearl" appearance)
*   **E**rythematous skin base
*   **A**ge less than 5 years
*   **R**esolves spontaneously (self-limiting within 2 years)
*   **L**esions are tense bullae
*   **S**plit is dermoepidermal / **S**teroids for severe cases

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
