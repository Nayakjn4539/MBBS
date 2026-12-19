---
status: pending
tags: []
subject: Pharmacology
topic: Hematinics
up: 661
---

# Acute Iron Poisoning

Acute iron poisoning is a severe and potentially fatal toxicological emergency. Historically, it has been most common in the pediatric population due to accidental ingestion of sugar-coated iron supplements, though incidence has decreased with the advent of child-resistant packaging and parental education. 

#### Toxicity Thresholds
The severity of toxicity depends on the total amount of elemental iron ingested, rather than the total salt weight.
*   **Toxic Effects Expected:** Ingestion of **$\ge$ 20 mg/kg** of elemental iron.
*   **Lethal Dose:** Ingestion of **$\ge$ 60 mg/kg** of elemental iron can be fatal.

**Table: Elemental Iron Content of Common Iron Preparations**
| Iron Preparation | Percentage of Elemental Iron |
| :--- | :--- |
| Carbonyl iron | 100% |
| Ferrous fumarate | 33% |
| Ferrous sulfate (anhydrous) | 30% |
| Ferrous sulfate (hydrated) | 20% |
| Ferric ammonium citrate | 18% |
| Ferrous gluconate | 12% |

#### Clinical Manifestations
The clinical presentation of iron toxicity often progresses through sequential phases, though overlapping can occur. The amount of elemental iron ingested dictates whether the patient experiences a latent period or rapidly progresses to severe multisystem involvement. 

*   **Gastrointestinal Phase (Early):** Severe local mucosal irritation leading to nausea, vomiting, [[hematemesis]], [[Chronic abdominal pain|abdominal pain]], and dark/bloody [[Epidemiology & control of acute diarrheal disease\|diarrhea]].
*   **Latent Phase:** A deceptive period of apparent clinical improvement or stabilization. 
*   **Systemic Toxicity Phase:** Rapid progression to hypovolemia, [[Postural Hypotension|hypotension]], cardiovascular collapse, [[Clotting Factors|coagulopathy]], and severe [[metabolic acidosis]]. 
*   **Late Complications:** Hepatic failure, multisystem organ failure, [[coma]], and potentially death. 

#### Diagnosis & Investigations
*   **Serum Iron Levels:** 
    *   Levels between **500 and 1000 μg/dL** are highly associated with [[shock]]. 
    *   Levels **> 1000 μg/dL** are associated with high mortality and death.
*   **Radiological Imaging:** Iron is highly radiopaque. An abdominal radiograph may reveal unabsorbed iron tablets or fragments in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]. 
*   **Routine Labs:** Assess for metabolic acidosis, [[hypocalcemia]], and elevated serum creatinine or liver enzymes.

> [!warning] Diagram Alert
> Flowchart illustrating the phases of acute iron toxicity, diagnostic workup including abdominal X-ray, and step-by-step treatment protocol highlighting indications for Deferoxamine.

#### Management of Acute Iron Poisoning

**1. General Supportive Measures**
*   Hospitalization and strict clinical monitoring.
*   Maintain airway, breathing, and circulation.
*   Aggressive [[Burns#Fluid Resuscitation|fluid resuscitation]] and electrolyte balance maintenance (e.g., normal saline or dextrose infusions).
*   Correct metabolic acidosis with intravenous [[sodium bicarbonate]] if necessary. 
*   Use [[Anticonvulsants#Diazepam|diazepam]] intravenously to manage any secondary convulsions.

**2. Gastrointestinal Decontamination**
*   **Recommended:** Whole bowel irrigation (WBI) is indicated for clearing sustained-release preparations or heavy pill burdens. [[Gastric lavage]] may be attempted if the patient presents early. 
*   **Contraindicated:** Activated charcoal does NOT adsorb metals like iron and should **not** be administered.

**3. Specific Antidote Therapy: Deferoxamine**
Deferoxamine (or [[Desferrioxamine]]) is a highly specific iron chelator that binds free iron in the bloodstream to form a water-soluble complex called ferrioxamine, which is then safely excreted in the urine.

*   **Indications:** Patients presenting with systemic symptoms (e.g., shock, severe acidosis) or dangerously high serum iron levels.
*   **Dosage & Administration:** 
    *   **In Shock/Cardiovascular Collapse:** Administer via continuous intravenous infusion at **10 to 15 mg/kg/hr** in a 5% glucose solution. The maximum dose is **80 mg/kg/24 hours** (or 6–8 g/day). *Note: 100 mg of deferoxamine binds 8.5 mg of iron.*
    *   **Without Shock:** Can be administered via intramuscular injection at a dose of 50 mg/kg (maximum 1 g per dose), followed by 500 mg every 4 to 12 hours if needed. 
*   **Cautions & Adverse Effects:** Rapid IV boluses of deferoxamine can trigger severe hypotension. Long-term use in chronic overload states can cause neurotoxicity (visual/auditory changes) or a pulmonary syndrome. It is contraindicated in patients with severe renal insufficiency or anuria.

**4. Alternative Chelating Agents**
*   Calcium edetate or DTPA can be utilized in resource-limited settings if deferoxamine is unavailable.
*   *Warning:* [[Dimercaprol]] (BAL) is strictly **contraindicated** in iron poisoning because the resulting iron-dimercaprol chelate complex is highly toxic to the body.

***

**Mnemonic for Acute Iron Poisoning Management:**
**"IRON CLEARS"**
**I** - **I**V fluids (resuscitation for shock)
**R** - **R**adiograph (abdominal X-ray to spot radiopaque pills)
**O** - **O**xygen and airway maintenance
**N** - **N**o activated charcoal (it does not bind iron)
**C** - **C**heck serum iron levels (>500 µg/dL indicates severe toxicity)
**L** - **L**avage or whole bowel irrigation
**E** - **E**lectrolytes and acidosis correction (sodium bicarbonate)
**A** - **A**ntidote: **Deferoxamine**
**R** - **R**ed/pink urine indicates successful excretion of ferrioxamine
**S** - **S**top Dimercaprol (BAL is contraindicated!)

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
