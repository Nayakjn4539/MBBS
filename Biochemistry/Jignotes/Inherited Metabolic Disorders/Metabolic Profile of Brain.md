---
status: pending
tags: []
subject: Biochemistry
topic: Inherited Metabolic Disorders
up: 543
---
# Metabolic Profile of Brain

The brain is a highly metabolically active organ with an obligatory requirement for a continuous energy supply. Although it constitutes only ~2% of total body weight, it consumes about 20% of the body's oxygen and a massive amount of ATP. This energy is primarily utilized to drive the [[Sodium-Potassium Pump]] (`Na+/K+ ATPase`) that maintains the resting membrane potential (-70 mV) necessary for the transmission of nerve impulses.

#### Primary Metabolic Fuels Based on Nutritional State

| Nutritional State | Primary Fuel Source | Alternative Fuel Source |
| :--- | :--- | :--- |
| **Well-Fed State** | [[Glucose]] (100%) | None |
| **Early Fasting** | Glucose | None |
| **Prolonged Starvation** | [[Ketone bodies]] (~75%) | Glucose (~25%) |

**1. Glucose Metabolism (Fed & Early Fasting States)**
*   The brain relies almost exclusively on Glucose under normal physiological conditions.
*   It consumes approximately **120 grams of glucose per day** (out of the ~160g required by the entire body).
*   **Transporters:**
    *   **[[Glucose Transporters|GLUT-1]]**: Located at the [[Blood-Brain Barrier\|blood-brain barrier]] (endothelial cells of cerebral capillaries).
    *   **GLUT-3**: Located directly on the neurons. It possesses the highest affinity (lowest Km) for glucose, ensuring the brain extracts glucose efficiently even at low blood concentrations.
*   **Pathways:** Glucose metabolism in the brain is strictly dependent on the oxidative pathway (involving aerobic glycolysis and the [[Citric Acid Cycle|TCA cycle]]). The brain lacks the capacity for significant anaerobic glycolysis or [[glycogen]] storage.

**2. Ketone Body Metabolism (Prolonged Starvation)**
*   During prolonged fasting or starvation, the brain undergoes metabolic adaptation to utilize Ketone bodies (primarily beta-hydroxybutyrate and acetoacetate).
*   This physiological adaptation is critical as it spares muscle protein from being rapidly broken down to provide substrates for hepatic [[gluconeogenesis]].
*   **Constraint:** The brain *cannot* utilize [[Free fatty acids]] for energy because they cannot cross the blood-brain barrier. Therefore, it is entirely dependent on hepatic [[ketogenesis]] during starvation.

> [!warning] Diagram Alert
> Flowchart illustrating the metabolic shift in the brain from glucose utilization in the fed state to ketone body utilization during prolonged starvation, highlighting the selectivity of the blood-brain barrier.

---

### Brain Metabolism in Inherited Metabolic Disorders

Because of the brain's specialized fuel requirements and complete dependence on continuous ATP generation, it is highly susceptible to damage in various Inherited Metabolic Disorders.

**1. Hyperammonemia (e.g., Urea Cycle Disorders)**
*   **Mechanism of Toxicity:** [[Ammonia]] is highly neurotoxic. In [[Urea Cycle|Urea Cycle Disorders]], excess blood ammonia freely crosses the blood-brain barrier.
*   Inside the brain, ammonia reacts with alpha-ketoglutarate to form glutamate, and then further reacts with glutamate to form [[glutamine]] (catalyzed by glutamine synthetase).
*   **Consequence:** The massive depletion of alpha-ketoglutarate halts the TCA cycle. Since the brain relies exclusively on oxidative phosphorylation for ATP, this energy collapse leads to lethargy, seizures, and coma. Additionally, accumulating glutamine acts as an osmolyte, causing severe [[cerebral edema]].

**2. GLUT-1 Deficiency Syndrome (De Vivo Disease)**
*   **Defect:** An autosomal dominant mutation causing a defect in the GLUT-1 transporter.
*   **Consequence:** Failure to efficiently transport glucose across the blood-brain barrier.
*   **Clinical Presentation:** Patients present with infantile seizures, [[Congenital Toxoplasmosis|microcephaly]], developmental delay, and persistent neuroglycopenia despite having normal systemic blood glucose levels.
*   **Treatment:** A [[ketogenic diet]] is highly effective. It provides the brain with Ketone bodies, effectively bypassing the need for glucose transport via GLUT-1.

**3. Fatty Acid Oxidation Defects (e.g., MCAD Deficiency)**
*   **Defect:** An inability to perform [[beta-oxidation]] of medium-chain fatty acids during fasting.
*   **Consequence:** The liver cannot produce adequate ATP to sustain gluconeogenesis, nor can it synthesize Ketone bodies.
*   **Impact on Brain:** The brain is abruptly starved of *both* of its essential fuels (glucose and ketones), leading to profound, life-threatening hypoketotic hypoglycemia, coma, and potentially [[Sudden Infant Death Syndrome]]. 

**4. Lysosomal Storage Disorders (e.g., Tay-Sachs Disease)**
*   **Defect:** A defect in lysosomal hydrolases (e.g., beta-hexosaminidase A in [[Tay-Sachs disease]]).
*   **Consequence:** Progressive accumulation of complex lipids (like GM2 ganglioside) in the brain. 
*   **Impact on Brain:** Since the nervous system is rich in [[sphingolipids]] and [[gangliosides]], their impaired degradation leads to severe neurodegeneration, mental deterioration, blindness, and early death.

---

### Mnemonics

To remember the brain's unique metabolic profile and vulnerabilities, remember **"B-R-A-I-N"**:
*   **B**lood-Brain Barrier blocks Free fatty acids.
*   **R**elies on Glucose (via GLUT-1 & GLUT-3).
*   **A**mmonia toxicity stops TCA cycle (depletes alpha-ketoglutarate).
*   **I**mpulse transmission demands ATP (for the Na+/K+ pump).
*   **N**eeds Ketone bodies in starvation.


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
