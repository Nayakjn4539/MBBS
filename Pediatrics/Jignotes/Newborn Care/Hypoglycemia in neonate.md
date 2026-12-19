---
status: pending
tags: []
subject: Pediatrics
topic: Newborn Care
up: 150
---

# Hypoglycemia in neonate

### Hypoglycemia in Neonates

**Definition**
Neonatal hypoglycemia is operationally defined as a [[Blood glucose homeostasis|blood glucose]] level of less than 40 mg/dL (< 2.2 mmol/L) or a plasma glucose level of less than 45 mg/dL (< 2.6 mmol/L). Prolonged or severe drops in glucose can lead to permanent neurological damage and hypoglycemic brain injury. At birth, the sudden discontinuation of nutrients from the placenta causes a physiological fall in plasma glucose, which is usually countered by a surge in [[Blood Glucose Regulation#Counter-Regulatory Hormones|counter-regulatory hormones]] (adrenaline, growth hormone, cortisol, and glucagon).

---

#### High-Risk Neonates (Indications for Screening)
Screening should be actively performed in newborns who are at risk of developing hypoglycemia due to altered metabolic demands, depleted stores, or hyperinsulinemia.

**Maternal Risk Factors:**
*   Infant of diabetic mother (IDM) or mother with gestational diabetes mellitus
*   Maternal use of medications like terbutaline, labetalol, or oral hypoglycemic agents
*   Rh hemolytic disease
*   Family history of genetic forms of hypoglycemia

**Neonatal Risk Factors:**
*   **Prematurity:** Gestational age < 35 weeks
*   **Low Birth Weight:** Birth weight < 2,000 g
*   **Small for Gestational Age (SGA):** Birth weight < 10th centile 
*   **Large for Gestational Age (LGA):** Often associated with maternal diabetes
*   **Sick Neonates:** Conditions such as [[perinatal asphyxia]], [[neonatal sepsis]], [[hypothermia]], or [[shock]]
*   **Congenital Syndromes:** e.g., Beckwith-Wiedemann syndrome (associated with hyperinsulinemia)
*   Neonates receiving parenteral nutrition

---

#### Screening Schedule
Targeted screening is essential as many neonates may remain asymptomatic while sustaining ongoing brain injury.

| Category of Neonate | Recommended Screening Schedule |
| :--- | :--- |
| **At-risk neonates** (Asymptomatic) | 2, 6, 12, 24, 48, and 72 hours after birth |
| **Sick neonates** | Every 6–8 hours |

---

#### Clinical Features
Symptoms of hypoglycemia in neonates are often non-specific and mimic other conditions like neonatal sepsis or [[hypocalcemia]]. Some neonates may be completely asymptomatic. 

**Mnemonic to remember clinical features:** **SHAPES**
*   **S** - **S**eizures / **S**weating / **S**tupor
*   **H** - **H**ypothermia / **H**ypotonia (floppiness)
*   **A** - **A**pnea / **A**pathy
*   **P** - **P**oor feeding / **P**allor
*   **E** - **E**ncephalopathy (lethargy, coma, altered conscious level)
*   **S** - **S**hakiness (jitteriness, tremors)

---

#### Diagnosis
*   **Bedside Testing:** Point-of-care reagent strips (glucometer) are widely used for rapid screening using the glucose oxidase method. However, they may overestimate hypoglycemia.
*   **Laboratory Confirmation:** The gold standard is laboratory diagnosis using fluoride bulbs. Treatment should *not* be delayed while waiting for lab results if the bedside test is low.
*   **Advanced Monitoring:** Continuous glucose monitoring sensors (CGMS) involve subcutaneous probe insertion and are currently under study for reliability in neonates.

---

#### Management Protocol

> [!warning] Diagram Alert
> Flowchart detailing the step-by-step management of asymptomatic and symptomatic neonatal hypoglycemia, including glucose administration routes and dosages

The primary goal is the rapid restoration of normal blood glucose levels to prevent neurodevelopmental disability.

**1. Asymptomatic Hypoglycemia (Able to feed)**
*   Continue or initiate breastfeeding immediately.
*   If unable to breastfeed directly but able to swallow: Give 20–50 mL (10 mL/kg) of expressed breastmilk, standard infant formula, or sugar water (sucrose solution: 4 rounded teaspoons in 1 cup of water).
*   Recheck blood glucose 30 minutes after feeding.
*   If the infant does not improve or glucose remains low, escalate to intravenous (IV) therapy.

**2. Symptomatic Hypoglycemia (Lethargic, Unconscious, or Convulsing)**
*   **Immediate IV Bolus:** Administer a bolus of 2–5 mL/kg of 10% Dextrose intravenously over 5 minutes.
*   **Continuous Infusion:** Follow the bolus with a continuous glucose infusion rate (GIR) of 6–8 mg/kg/min. 
*   **Monitoring:** Monitor blood glucose every 30 minutes until stable, then every 4 hours. 
*   **Refractory Cases:** If seizures or severe hypoglycemia persist despite high GIR, medications like [[glucagon]] or [[Topical and Systemic Corticosteroids|corticosteroids]] may be required.

**3. Supportive Care**
*   Maintain a thermoneutral environment to prevent hypothermia, which exacerbates hypoglycemia.
*   Treat underlying conditions such as neonatal sepsis or hypoxemia.

---

#### Prognosis and Follow-Up
The outcome is determined by the duration and severity of the hypoglycemic insult, as well as associated comorbidities. 
*   **Complications:** Prolonged hypoglycemia can result in mental retardation, [[epilepsy]], [[cerebral palsy]], and cortical blindness.
*   **Follow-up Schedule:** High-risk graduates require rigorous neurodevelopmental follow-up at 3, 6, 9, 12, and 18 months of corrected age to assess vision, hearing, growth, and motor performance.
*   **Imaging:** [[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic resonance imaging]] (MRI) of the brain at 4–6 weeks can help map the extent of the hypoglycemic brain injury.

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
