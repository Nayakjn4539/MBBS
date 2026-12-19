---
status: pending
tags: []
subject: Pharmacology
topic: Immunosuppressants
up: 1339
---

# Rho immunoglobulin

### Overview of Rho(D) Immune Globulin

Rho(D) immune globulin (also known as anti-RhD immunoglobulin) is a specialized immunosuppressant and [[passive immunization]] agent. It consists of specific [[antibodies]] directed against the Rho(D) antigen found on red blood cells. In clinical practice, it is primarily used to prevent maternal alloimmunization and protect future pregnancies from [[hemolytic disease of the newborn]].

> [!warning] Diagram Alert
> flowchart showing the mechanism of Rho(D) immune globulin binding to fetal Rh-positive red blood cells in maternal circulation, thereby preventing maternal immune system activation and antibody production

### Mechanism of Action

*   **Antigen Masking and Clearance:** When fetal Rh-positive red blood cells enter the bloodstream of an Rh-negative mother (e.g., during delivery, trauma, or pregnancy termination), the maternal immune system recognizes the Rho(D) antigen as foreign.
*   **Immunosuppression via Passive Immunity:** Administering Rho(D) immune globulin provides [[passive immunity]]. The exogenous antibodies quickly bind to and coat the fetal red blood cells in the maternal circulation.
*   **Prevention of Sensitization:** By masking the antigenic sites and promoting the rapid phagocytosis of these cells by the maternal reticuloendothelial system, the drug prevents the maternal [[lymphocytes]] from recognizing the antigen. 
*   **Outcome:** This effectively halts the activation of the maternal immune response and prevents the de novo synthesis of maternal anti-RhD antibodies, safeguarding subsequent Rh-positive pregnancies.

### Clinical Indications

The administration of Rho(D) immune globulin is strictly indicated for an Rh-negative mother in specific obstetrical scenarios involving a potentially Rh-positive fetus (or an Rh-positive father if fetal blood type is unknown):
1.  **Post-Partum:** Following the birth of an Rh-positive baby.
2.  **Uncompleted Pregnancies:** Following any miscarriage, medical abortion, or [[ectopic pregnancy]].
3.  **Sensitizing Events:** Any maternal-fetal hemorrhage scenario (e.g., amniocentesis, chorionic villus sampling, or abdominal trauma during pregnancy).

### Dosage and Administration

The standard dose and administration protocols ensure that sufficient antibodies are present to neutralize any fetal [[Red Cells|erythrocytes]] that have crossed the placental barrier.

| Clinical Scenario | Recommended Dose | Route of Administration | Target Patient |
| :--- | :--- | :--- | :--- |
| **Full-term delivery** (of Rh+ baby) | 300 µg (micrograms) | Intramuscular injection (IM) | Rh-negative mother |
| **Uncompleted pregnancy** (with Rh+ father) | 300 µg (or microdose depending on gestation) | Intramuscular injection (IM) | Rh-negative mother |

### Preparations Available

Various human-derived formulations of Rho(D) immune globulin are available to suit different clinical needs and routes of administration.

| Preparation Name | Formulation Type | Source |
| :--- | :--- | :--- |
| **Rho[D] IGIM** | Intramuscular preparation | Human |
| **Rho[D] IGIV** | Intravenous preparation | Human |
| **Rho[D] IG microdose** | Microdose preparation | Human |

### Easy to Remember Mnemonic

To remember the core indications for **RHO** immune globulin, think of **RHO**:
*   **R** - **R**h-negative mother (the sole recipient of the drug)
*   **H** - **H**emolytic disease prevention (the primary therapeutic goal)
*   **O** - **O**bstetrical events (birth, abortion, hemorrhage triggers administration)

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
