---
status: pending
tags: []
subject: Pathology
topic: Heart
up: 403
---

# Aortic Stenosis and Atresia

#### Overview
**[[Aortic Stenosis]]** and **Aortic Atresia** belong to the group of **Obstructive Congenital Heart Disease**. Together, they account for approximately 4-6% of all congenital heart anomalies. These conditions involve the narrowing (stenosis) or complete occlusion (atresia) of the aortic outflow tract, severely impeding the flow of oxygenated blood from the left heart to the systemic circulation.

#### Classifications and Locations
Congenital narrowing of the **Aortic Valve** or its surrounding structures can occur in three distinct anatomical locations:
*   **Valvular**: Narrowing directly at the level of the aortic valve cusps.
*   **Subvalvular**: Narrowing below the valve, located in the left ventricular outflow tract.
*   **Supravalvular**: Narrowing just above the valve in the ascending aorta.

> **Mnemonic:** To remember the locations of narrowing, think of a **"VSS"** (Very Small Space) restricting the blood flow: **V**alvular, **S**ubvalvular, **S**upravalvular.

#### Morphological and Pathological Features

**1. Aortic Stenosis**
*   **Ventricular Changes**: The obstruction to blood flow significantly increases the afterload. In congenital presentations, it is characteristically associated with a **Hypoplastic Left Ventricle**.
*   **Valvular Changes**: The condition may present as or progress into **Calcified Aortic Stenosis**, where calcium deposits stiffen the valve leaflets, further restricting the outflow.

**2. Aortic Atresia**
*   **Chamber Underdevelopment**: Characterized by a completely obstructed or imperforate aortic valve. This lack of forward flow during cardiac development results in profound underdevelopment of the left heart structures.
*   **Survival Dependency**: Because the systemic outflow is completely blocked, fetal and neonatal survival is entirely dependent on alternative shunting mechanisms. This includes a **[[Patent Ductus Arteriosus]]** (to supply systemic circulation from the right heart) and an **Atrial Septal Defect** (to allow pulmonary venous return to cross over to the right heart).

> [!warning] Diagram Alert
> Illustration showing the anatomical locations of valvular, subvalvular, and supravalvular aortic stenosis alongside a normal heart, and a comparative diagram of an atretic aortic valve with a hypoplastic left ventricle.

#### Clinical Consequences
*   **Mild to Moderate Stenosis**: May remain asymptomatic until later in life, eventually presenting with symptoms of restricted cardiac output (angina, syncope, or a systolic murmur).
*   **Severe Stenosis and Atresia**: Presents catastrophically in the neonatal period with severe hypoxemia, cyanosis, and systemic cardiovascular collapse as the **Patent Ductus Arteriosus** begins to close.
*   **General Complications**: Patients are at an increased risk for **Congestive Heart Failure**, **[[Infective Endocarditis]]**, and **[[Sudden Cardiac Death]]**.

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
