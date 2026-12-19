---
status: pending
tags: []
subject: Obstetrics
topic: Antepartum Hemorrhage
up: 134
---

# Indeterminate Bleeding and Vasa Previa

### Indeterminate Bleeding

Indeterminate Bleeding (also known as unclassified bleeding) refers to cases of vaginal bleeding in late pregnancy where the exact anatomical or pathological cause is not clearly understood. 

#### Diagnostic Approach
The diagnosis of indeterminate bleeding is strictly a **diagnosis of exclusion**. Before assigning this diagnosis, the obstetrician must systematically rule out the major and local causes of antepartum hemorrhage. 

**Conditions that must be excluded first:**
*   [[Placenta previa]]
*   Placental abruption (Abruptio placentae)
*   Local causes of the genital tract (e.g., cervical lesions, vaginal trauma)

#### Etiologies of Indeterminate Bleeding
Once major causes are excluded, the bleeding may be attributed to several less common or transient phenomena. 

| Pathological Entity | Description |
| :--- | :--- |
| **[[Indeterminate Bleeding and Vasa Previa#Vasa Previa\|Vasa Previa]] Rupture** | Tearing of unprotected fetal vessels crossing the cervical os. |
| **Marginal Sinus Hemorrhage** | Bleeding originating from the marginal venous sinus of the placental disc. |
| **Circumvallate Placenta** | A morphological abnormality of the placenta where the fetal membranes double back on the fetal side around the edges, predisposing to marginal bleeding. |
| **Marked Decidual Reaction** | Excessive physiological response of the endocervix to pregnancy hormones, rendering the tissue friable and prone to bleeding. |
| **Excessive Blood Show** | A heavy expulsion of the cervical mucus plug mixed with blood as the cervix begins to dilate and efface. |

**Mnemonic to remember causes of Indeterminate Bleeding:**
**V**ery **M**uch **C**oncealed **D**iagnoses & **S**how
*   **V**asa previa
*   **M**arginal sinus hemorrhage
*   **C**ircumvallate placenta
*   **D**ecidual reaction (marked, on endocervix)
*   **S**how (excessive)

> [!warning] Diagram Alert
> flowchart showing the diagnostic exclusion pathway for late-pregnancy vaginal bleeding, starting with ultrasound to rule out placenta previa, followed by clinical assessment for abruption and local lesions, ending at indeterminate bleeding

---

### Vasa Previa

Vasa previa is a highly dangerous obstetric condition associated with torrential bleeding in labor and profound fetal consequences. 

#### Pathophysiology and Anatomy
In a normal pregnancy, the umbilical cord inserts directly into the central mass of the placental disc. However, in vasa previa, there is a velamentous cord insertion. 
*   The umbilical vessels insert into the amniotic membranes rather than the placental mass.
*   These unprotected fetal vessels course through the fetal membranes and come to lie directly over or in close proximity to the internal cervical os.
*   Because these vessels are positioned ahead of the fetal presenting part, they are highly vulnerable to compression or tearing, especially during the rupture of membranes (spontaneous or artificial).

#### Epidemiology and Risk Factors
*   **Incidence:** Occurs in approximately 1 in 1500 pregnancies.
*   **Mortality:** Associated with a very high fetal mortality rate (roughly 20%) if the condition remains undiagnosed prior to rupture.
*   **Risk Factors:** Highly associated with a low-lying placenta and velamentous cord insertion.

#### Clinical Presentation
The hallmark of ruptured vasa previa is the stark disproportion between the amount of visible maternal blood loss and the severity of fetal distress. 

*   **Painless Bleeding:** The patient typically presents with a small amount of painless vaginal bleeding. 
*   **Fetal Origin of Blood:** The blood lost entirely belongs to the fetus, not the mother. 
*   **Profound Fetal Distress:** Because the fetal total blood volume is exceedingly small, even a minimal amount of vaginal bleeding leads to rapid fetal hemorrhagic anemia, [[hypovolemic shock]], and severe fetal distress (e.g., sudden fetal bradycardia or non-reassuring heart rate tracings).
*   The fetal distress does *not* coincide proportionally with the seemingly small amount of visible blood loss.

#### Management and Delivery
Because the bleeding is fetal and exsanguination can occur in minutes, prompt recognition and delivery are life-saving.

1.  **Mode of Delivery:** An emergent [[cesarean section]] is definitively indicated to rescue the fetus and prevent further fetal hemorrhage.
2.  **Neonatal Resuscitation:** The neonatal team must be prepared to treat severe neonatal hemorrhagic anemia aggressively, which often requires immediate neonatal blood transfusion and volume expansion.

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
