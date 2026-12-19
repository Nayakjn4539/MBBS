---
status: pending
tags: []
subject: Pharmacology
topic: Antiviral Drugs
up: 1101
---

# Baloxavir Marboxil

### Mechanism of Action
* **Class:** Antiviral agent / Inhibitor of Viral Cap-Dependent Endonuclease.
* **Mechanism:** Baloxavir marboxil acts by blocking the initiation of mRNA synthesis. It selectively inhibits the cap-dependent endonuclease enzyme, which is an essential component of the viral [[Inhibitors of RNA Synthesis|RNA polymerase]] complex required for viral replication. 

> [!warning] Diagram Alert
> Flowchart demonstrating the mechanism of action of Baloxavir Marboxil inhibiting viral cap-dependent endonuclease within the influenza replication cycle

### Antimicrobial Spectrum and Clinical Indications
* **Spectrum:** Highly active against both influenza A and influenza B viruses.
* **Therapeutic Uses:**
  1. **Treatment:** Indicated for the treatment of acute, uncomplicated [[influenza]] in patients $\ge$ 12 years of age, including those at high risk of developing flu-related complications.
  2. **Prophylaxis:** Utilized as a postexposure preventative therapy against developing influenza.

### Pharmacokinetics and Metabolism (ADME)
* **Prodrug Activation:** Baloxavir marboxil is a prodrug that is rapidly and completely hydrolyzed in the intestine, blood, and liver into its active form, baloxavir acid. This hydrolysis is primarily mediated by arylacetamide deacetylase (AADAC).
* **Metabolism:** The active baloxavir acid is predominantly metabolized by the enzyme UGT1A3, with only a minor contribution from CYP3A4.
* **Elimination:** It is primarily eliminated via biliary excretion. Renal excretion of the parent drug is negligible. 
* **Half-life ($t_{1/2}$):** Exhibits a prolonged terminal half-life of approximately 79 to 80 hours. This extended half-life allows for a highly convenient single-dose treatment regimen.
* **Protein Binding:** Highly bound to plasma proteins (~93%).
* **Absorption Peak ($T_{max}$):** Reaches peak plasma concentration around 4 hours post-dose.

| Pharmacokinetic Parameter | Profile |
| :--- | :--- |
| **Oral Bioavailability** | Excellent, but highly susceptible to reduction by food and polyvalent cations |
| **Half-life** | ~80 hours |
| **Metabolism** | Hydrolysis to active acid form, followed by UGT1A3 glucuronidation |
| **Excretion** | Predominantly biliary/feces (Renal is negligible) |

### Dosing Guidelines
* Administered orally as a single dose (available as a tablet or suspension).
* **Weight-based dosing parameters:**
  * Body weight < 80 kg: 40 mg single dose.
  * Body weight $\ge$ 80 kg: 80 mg single dose.
* **Special Populations:** No dose adjustment is required for elderly patients (Age $\ge$ 65 years) or for patients with mild-to-moderate renal impairment (creatinine clearance $\le$ 50).

### Important Drug and Food Interactions
* **Chelation Risk:** Baloxavir marboxil binds strongly to polyvalent cations, which drastically curtails its absorption and clinical efficacy.
* **Contraindicated Co-administrations:** Must **NOT** be administered with dairy products, calcium-fortified beverages, antacids, polyvalent cation-containing laxatives, or oral supplements containing [[calcium]], [[iron]], [[magnesium]], zinc, aluminum, or [[selenium]].
* **Food Effect:** While it can be taken with or without food, administration with food significantly decreases the $C_{max}$ (by 48%) and the overall AUC (by 36%).

### Resistance
* **Mechanism of Resistance:** Resistance can emerge rapidly due to mutations in the viral polymerase acidic protein.
* **Key Mutation:** Variants with I38T/M/F substitutions exhibit reduced susceptibility to the drug. In clinical trials, this variant emerged in approximately 9.7% of treated patients, typically appearing at day 5 or later.

### Mnemonic
**"BALOXAVIR"**
* **B** - **B**locks cap-dependent endonuclease
* **A** - **A**ctive against Influenza A & B
* **L** - **L**ong half-life (~80 hrs, allowing single dose)
* **O** - **O**ral administration
* **X** - **X**-out cations (Avoid Ca, Mg, Fe, Zn, Al, Se supplements/antacids)
* **A** - **A**cid is the active form (Baloxavir acid)
* **V** - **V**ariants with I38T/M/F mutations cause resistance
* **I** - **I**ndicated for $\ge$ 12 years old
* **R** - **R**oute of elimination is primarily Biliary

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
