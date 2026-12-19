---
status: pending
tags: []
subject: Obstetrics
topic: Special Topics In Obstetrics
up: 289
---

# Endotoxic Shock in Obstetrics

#### Definition and Pathogenesis
Endotoxic shock, also known as bacteremic shock or [[septic shock]], is a life-threatening complication resulting from a severe systemic inflammatory response to bacterial infections. It is primarily induced by circulating bacterial by-products such as [[Mechanisms of Bacterial Injury#Endotoxins|endotoxins]] or [[Mechanisms of Bacterial Injury#Exotoxins|exotoxins]]. This triggers a cascade of inflammatory mediators leading to profound hypotension, widespread tissue hypoperfusion, and multi-organ dysfunction. 

#### Common Obstetric Causes
The conditions that most frequently precipitate the sepsis syndrome and subsequent shock in pregnant or postpartum women include:
*   [[Pyelonephritis]]
*   Chorioamnionitis
*   [[Puerperal sepsis]]
*   [[Septic abortion]]
*   [[Necrotizing fasciitis]]

#### Principles of Management
The management of endotoxic shock requires immediate, aggressive, and multidisciplinary intervention. The core principles can be divided into supportive care and definitive infection eradication.

**1. Fluid and Electrolyte Balance**
*   **Volume Resuscitation:** Initiate rapid crystalloid infusion to restore intravascular volume and improve tissue perfusion.
*   **Monitoring:** Strict monitoring of fluid status is essential. This is typically achieved by measuring central venous pressure (CVP) to guide fluid administration and prevent fluid overload.

**2. Respiratory Support**
*   **Oxygenation:** Administer supplemental oxygen to maintain optimal arterial PO2 and arterial PCO2 levels.
*   **Advanced Airway Management:** In severe cases, or if the patient develops adult respiratory distress syndrome, [[endotracheal intubation]] and mechanical ventilation may be necessary to support breathing.

**3. Circulatory Support**
*   **Inotropes:** If hypotension persists despite adequate fluid resuscitation, inotropes such as [[Dopamine Precursor - Levodopa|dopamine]] or dobutamine are used to support myocardial contractility and cardiac output.
*   **Vasopressors:** Cautious use of vasopressor drugs may be indicated, but they should generally be kept to a minimum because profound peripheral vasoconstriction is often already present in the later stages of shock.

**4. Infection Control**
*   **Medical Therapy:** Prompt administration of intensive antibiotic therapy (broad-spectrum) is a cornerstone of treatment to halt the spread of infection.
*   **Surgical Management:** Eradication of the source of infection is vital for survival. Surgical removal of septic foci may include:
    *   Wound debridement or drainage of an abscess.
    *   Uterine curettage to remove retained infected products.
    *   [[Hysterectomy]] if the uterus is the primary source of uncontrollable sepsis.
    *   Percutaneous nephrostomy to relieve obstructed, infected urinary tracts.

**5. Specific Management for Complications**
*   **Renal Support:** Hemodialysis may be required if the patient develops [[acute renal failure]] secondary to prolonged hypoperfusion.
*   **Hematologic Support:** [[Cross Matching and Principles of Blood Transfusion|Blood transfusion]] is indicated to improve oxygen-carrying capacity or address coagulopathies.

> [!warning] Diagram Alert
> Flowchart demonstrating the algorithm for evaluation and management of sepsis syndrome including fluid resuscitation, respiratory support, antimicrobial therapy, and surgical management of septic foci

#### Summary of Management Goals

| Goal | Target Intervention |
| :--- | :--- |
| **Restore Perfusion** | Rapid crystalloid infusion, monitor central venous pressure, administer dopamine or dobutamine |
| **Maintain Oxygenation** | O2 supplementation, endotracheal intubation, mechanical ventilation |
| **Eradicate Source** | Intensive antibiotic therapy, surgical debridement, uterine curettage, hysterectomy |
| **Manage Complications** | Hemodialysis for acute renal failure, blood transfusion |

**Mnemonic to remember the management of Endotoxic Shock:**
**F-R-I-C-S**
*   **F**luid and electrolyte balance (Rapid fluids, monitor central venous pressure)
*   **R**espiratory support (Oxygenation, mechanical ventilation)
*   **I**nfection control (antibiotic therapy, surgical removal of foci)
*   **C**irculatory support (inotropes like dopamine)
*   **S**pecific management (hemodialysis, blood transfusion)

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
