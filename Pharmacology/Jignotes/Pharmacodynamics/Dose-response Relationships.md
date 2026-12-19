---
status: pending
tags: []
subject: Pharmacology
topic: Pharmacodynamics
up: 38
---

# Dose-response Relationships

Pharmacodynamics describes the relationship between the concentration or dose of a drug and the magnitude of the elicited biological response. Understanding these relationships is critical for determining the safety, efficacy, and appropriate dosage of therapeutic agents. 

#### Fundamental Principles
The interaction between a drug and its receptor follows the law of mass action. The fundamental binding reaction produces a drug-receptor complex that yields a biological effect.

*   **Affinity**: The tendency of a drug to bind to its target receptor. It is quantitatively described by the equilibrium dissociation constant (**$K_D$**).
    *   $K_D$ represents the drug concentration at which 50% of the available receptors are occupied.
    *   Affinity is inversely proportional to $K_D$ (lower $K_D$ = higher affinity).
*   **Intrinsic Activity**: The ability of the drug to activate the receptor upon binding.

---

### Graded Dose-Response Curve

The **Graded Dose-Response Curve** measures the continuous, gradual response of a biological system (e.g., a single individual or isolated tissue) to increasing doses of a drug. As the dose increases, the magnitude of the response increases until it reaches a plateau.

*   **Arithmetic Scale**: Plotting drug dose versus response produces a **hyperbolic curve**.
*   **Semi-logarithmic Scale**: Plotting the *logarithm* of the drug dose versus response produces a **sigmoidal (S-shaped) curve**.
    *   *Advantage*: A logarithmic scale allows a wide range of doses to be displayed on a single graph and provides a linear relationship in the intermediate (30%–70%) response zone, making it easier to compare different [[Mechanism of Drug Action - Receptors#Agonists|agonists]] and study [[Mechanism of Drug Action - Receptors#Antagonists|antagonists]].

> [!warning] Diagram Alert
> Graded dose-response curve showing a hyperbolic curve on an arithmetic scale and a sigmoidal curve on a semi-logarithmic scale

#### Key Parameters Derived from Graded Curves
| Parameter | Definition | Clinical Significance |
| :--- | :--- | :--- |
| **Efficacy ($E_{max}$)** | The maximal clinical effect or response a drug can produce. Represented by the *height* or *maxima* of the curve. | The most crucial clinical factor when choosing a drug. A highly efficacious drug can achieve a greater maximum response than a less efficacious one. |
| **Potency ($EC_{50}$)** | The relative dose of a drug required to produce a specific response (usually 50% of the maximum response). Represented by the *position of the curve on the dose axis*. | Left-shifted curves indicate higher potency (less drug needed). Right-shifted curves indicate lower potency. Potency determines the required dose but does not alter maximum effectiveness. |

*Note: Efficacy and potency vary independently. For example, [[Aspirin#Aspirin|Aspirin]] is less potent and less efficacious than [[Morphine]]. [[Anticonvulsants|Diazepam]] is more potent but less efficacious as a CNS depressant than Pentobarbitone.*

---

### Quantal Dose-Response Curve

The **Quantal Dose-Response Curve** measures an "all-or-none" (binary) response in a population of subjects. It evaluates whether a subject responds (e.g., sleep, pain relief, convulsion, death) at a given dose.

*   **Frequency Distribution**: Plotting the number of individuals responding versus log dose yields a **bell-shaped curve** (normal distribution).
*   **Cumulative Frequency**: Plotting the cumulative percentage of individuals responding at or below a given dose yields a **sigmoidal curve**.

> [!warning] Diagram Alert
> Quantal dose-response curves showing both a bell-shaped frequency distribution bar chart and a sigmoidal cumulative frequency curve for therapeutic effect and toxicity

#### Key Parameters Derived from Quantal Curves
*   **Median Effective Dose ($ED_{50}$)**: The dose that produces a desired therapeutic effect in 50% of the population.
*   **Median Toxic Dose ($TD_{50}$)**: The dose that produces a specific toxic effect in 50% of the population.
*   **Median Lethal Dose ($LD_{50}$)**: The dose that causes death in 50% of experimental animals.

---

### Drug Safety and Therapeutic Index

Quantal dose-response curves are essential for determining the safety margin of a medication by comparing the curves for therapeutic effect and toxic effect.

#### Therapeutic Index (TI)
The TI is a measure of a drug's safety, indicating the margin between effective and toxic doses. 
*   **Formula**: **$TI = \frac{LD_{50}}{ED_{50}}$** (in animals) or **$TI = \frac{TD_{50}}{ED_{50}}$** (in humans).
*   A larger TI value indicates a wider margin of safety. 
*   If the TI is small, the effective dose and toxic dose are close, requiring careful dosage calculation and therapeutic drug monitoring.

#### Certain Safety Factor (CSF)
A more stringent estimate of risk that measures the degree of overlap between lethal and therapeutic curves.
*   **Formula**: **$CSF = \frac{LD_1}{ED_{99}}$** (Ratio of the dose lethal to 1% of patients vs. the dose effective in 99% of patients).

#### Clinical Application of Therapeutic Index
| Type | Characteristics | Examples |
| :--- | :--- | :--- |
| **Wide / Broad TI** | Large margin of safety. High doses can be given without severe toxicity. | [[Antibacterials that Inhibit Cell Wall Synthesis\|Penicillin]], Diazepam, [[Paracetamol]] |
| **Narrow / Low TI** | Small difference between therapeutic and toxic doses. High risk of adverse effects. | Cytotoxic agents, [[Lithium]], [[Digoxin]] |

**Mnemonic for Narrow Therapeutic Index Drugs:**
**"W**arning! **P**atients **C**an **D**ie **L**ethally **G**iven **A**nesthetics"
*   **W** - Warfarin
*   **P** - [[Phenytoin]]
*   **C** - [[Carbamazepine]]
*   **D** - Digoxin
*   **L** - Lithium
*   **G** - [[Gentamicin]]
*   **A** - Antiepileptics / Anesthetics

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
